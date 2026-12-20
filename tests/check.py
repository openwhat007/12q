"""Offline checks by default. Only --live sends the synthetic cases to Claude Code."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
NAME = "12q"
PACKAGE = ("SKILL.md", "LICENSE", "references/methods.md", "references/methods.zh-CN.md")
CASES = [
    ("zh", "four", "上周100人到店、20人购买，本周200人到店、30人购买。可以说促销成功了吗？"),
    ("en", "four", "Three sales reps forwarded 12 feature requests for bulk export. Should we add it to the next sprint?"),
    ("zh", "one", "AI 帮我写文章后阅读量上升了，但文字越来越不像我。只问一句。"),
    ("en", "one", "Just one question. Signups doubled, but paid upgrades stayed flat. Should we repeat the campaign?"),
    ("zh", "twelve", "企业 AI 产品要按席位收费吗？展开十二问。"),
    ("en", "twelve", "Our research tool bills per seat. Should we switch to usage? Show all twelve."),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_answer(text, language, mode):
    clean = re.sub(r"[*_`]", "", text.strip())
    chinese = re.search(r"[\u4e00-\u9fff]", clean)
    require(bool(chinese) == (language == "zh"), "unexpected language")
    if mode == "twelve":
        return check_twelve(clean, language)
    count = len(re.findall("[?？]", clean))
    label = r"^(?:[-+>#\s]|\d+\.)*L([1-4])(?![a-z0-9])"
    if mode == "one":
        require(count == 1 and clean.endswith(("?", "？")), "expected just one question")
        require(not re.search(r"\bL[1-4]\b", clean), "unexpected levels in one-question mode")
        return
    levels = []
    for line in clean.splitlines():
        match = re.match(label, line)
        if match:
            levels.append(match.group(1))
            require(re.split("[?？]", line)[-1].strip(" .。—·()（）"), "missing method label")
            require(len(re.findall("[?？]", line)) == 1, "expected one question per level")
    require(levels == list("1234") and count == 4, "expected one L1–L4 sequence")
    prefix = "先问" if language == "zh" else "Start with"
    picks = re.findall(prefix + r"\s*L([1-4])(?![a-z0-9])", clean, re.I)
    require(len(picks) == 1, "expected a single priority")
    return "L" + picks[0]


def check_twelve(text, language, standard=None):
    """Verify the public expansion, including the mapping back to the shortlist."""
    rows = []
    picks = []
    for line in text.splitlines():
        cells = [s.strip() for s in line.strip().strip("|").split("|")]
        if not re.fullmatch(r"L\d+[a-z]", cells[0]):
            continue
        require(len(cells) == 4, "expected four columns")
        key, question, method, flag = cells
        require(method and len(re.findall("[?？]", question)) == 1, "bad row " + key)
        rows.append((key, question))
        if "★" in flag:
            picks.append(key)
            if standard:
                matched = [line for line in standard.splitlines() if line.startswith("**" + key[:2])]
                require(len(matched) == 1 and question in matched[0] and method in matched[0],
                        "pick differs from example " + key)
    expected = ["L" + level + suffix for level in "1234" for suffix in "abc"]
    require([key for key, _ in rows] == expected, "expected L1a to L4c, three per level")
    require(len({q for _, q in rows}) == 12, "duplicate candidate")
    require([key[1] for key in picks] == list("1234"), "expected one pick per level")
    prefix = "先问" if language == "zh" else "Start with"
    priority = re.findall(prefix + r"\s*(L[1-4][a-c])(?![a-z0-9])", text, re.I)
    require(len(priority) == 1 and priority[0] in picks, "priority must be a starred ID")
    if standard:
        require(check_answer(standard, language, "four") == priority[0][:2], "priority changed")
    return picks, priority[0]


def check_promotion_claims(text):
    """Catch two known overclaims. A human still needs to review causality."""
    for fragment in re.split(r"[。；，！？\n]", text):
        if re.search(r"不是|不能|无法|不代表|不等于|未必|并非|假设|假如|不能断言|是否|如果|不一定", fragment):
            continue
        require(not re.search(r"(?:多出|增加|增量|带来|新增|多了|多卖).{0,6}(?:10|十)\s*(?:单|笔订单)", fragment),
                "buyer difference reported as orders")
        require(not re.search(r"(?:上周|上期).{0,10}(?:20|二十).{0,12}(?:本周|这周).{0,6}(?:也|都|又|仍)", fragment),
                "unjustified repeat-buyer claim")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check_docs():
    skill = read("SKILL.md")
    front = skill.split("---\n", 2)
    require(len(front) == 3 and not front[0], "invalid frontmatter delimiters")
    # Check only the fields this repository owns. This is not a general YAML parser.
    fields = dict(re.findall(r"^([a-z-]+): (.+)$", front[1], re.M))
    require(fields.get("name") == NAME and fields.get("description"), "wrong skill frontmatter")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', front[1], re.M)
    require(version, "missing version")
    require(not re.search(r"(?m)^!\x60", skill), "unexpected shell injection directive")
    docs = ["README.md", "README.en.md", "README.zh-CN.md", "SKILL.md", "examples/en.md",
            "examples/zh-CN.md", "tests/README.md", *PACKAGE[2:]]
    for file in docs:
        path = ROOT / file
        body = read(file)
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if link.startswith("https:"):
                continue
            target, _, anchor = link.partition("#")
            dest = path.parent / target if target else path
            require(dest.is_dir() if target.endswith("/") else dest.is_file(), "missing " + link)
            if anchor:
                require(f'id="{anchor}"' in read(dest), "missing explicit anchor " + link)
    require(read("README.md") == read("README.zh-CN.md"), "Chinese README copies differ")
    for filename, suffix, other in [("README.md", ".zh-CN", "README.en.md"),
                                    ("README.en.md", "", "README.md")]:
        doc = read(filename)
        require(f"]({other})" in doc, "language switch missing in " + filename)
        for stem in ("process", "lenses", "lenses-mobile"):
            asset = f"assets/{stem}{suffix}.svg"
            require(asset in doc and ET.parse(ROOT / asset).getroot().tag.endswith("}svg"), asset)
        require(f"openwhat007/{NAME}.git" in doc and f"/{NAME} " in doc, "usage")
        require(f"{NAME}-v{version[1]}.zip" in doc, "version mismatch")
        methods = f"references/methods{suffix}.md"
        require(methods in doc and methods in skill, "method link missing")
        groups = re.split(r"^## L[1-4] ", read(methods), flags=re.M)[1:]
        require(len(groups) == 4, "expected four method groups")
        for i, group in enumerate(groups):
            ids = re.findall(r"^### M(\d+) ", group, re.M)
            require(ids == [f"{n:02d}" for n in range(5*i+1, 5*i+6)], "method ID mismatch")
            for entry in group.split("### M")[1:]:
                require(len(re.findall(r"^- \*\*", entry, re.M)) == 3, "incomplete method")
    print("PASS metadata, docs, local links, diagrams and 20 methods in each language")


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise ValueError(f"{fn.__name__} accepted a deliberately broken case")


def offline():
    check_docs()
    check_promotion_claims("多了10位买家，不代表多了10单。")
    for claim in ["真正的增量只有10单。", "上周那20位买家本周也享受折扣。"]:
        reject(check_promotion_claims, claim)
    print("PASS two promotion regression checks and a qualified comparison")
    checked = 0
    selections = []
    for language, source in [("zh", "zh-CN"), ("en", "en")]:
        examples = (ROOT / "examples" / (source + ".md")).read_text(encoding="utf-8")
        commands = re.findall(r"^> /([a-z0-9-]+) ", examples, re.M)
        require(commands and set(commands) == {NAME}, "example command mismatch")
        for mode in ("four", "one"):
            cases = re.findall(r"<!-- " + mode + r" -->\n(.*?)\n<!-- end -->", examples, re.S)
            require(cases, "no example for " + language + "/" + mode)
            for text in cases:
                check_answer(text, language, mode)
                hint = "展开十二问" if language == "zh" else "Show all twelve"
                require((hint in text) == (mode == "four"), "incorrect expansion hint")
                checked += 1
                broken = text.replace("L3", "L2") if mode == "four" else text + " " + text
                reject(check_answer, broken, language, mode)
        pricing = examples.split('<a id="pricing"></a>')[1]
        standard = pricing.split("<!-- four -->")[1].split("<!-- end -->")[0].strip()
        picks, priority = check_twelve(pricing, language, standard)
        # Check the same table through the CLI response parser as well.
        expansion = pricing.split("<!-- end -->", 1)[1].split("\n\n**", 1)[0]
        require(check_answer(expansion, language, "twelve") == (picks, priority), "expansion parsing")
        selections.append((picks, priority))
        reject(check_twelve, pricing.replace("| L2a |", "| L2b |"), language)
        reject(check_twelve, pricing.replace("★ |", " |", 1), language)
        other = next(priority[:2] + suffix for suffix in "abc" if priority[:2] + suffix not in picks)
        reject(check_twelve, pricing.replace(f" {priority}**", f" {other}**"), language, standard)
        changed = re.sub(r"([?？])", r" (changed)\1", standard, count=1)
        reject(check_twelve, pricing, language, changed)
    require(selections[0] == selections[1], "translations have different shortlists")
    print(f"PASS {checked} example conversations and {checked} negative controls")
    print("PASS both 12 → 4 → 1 expansions, bilingual consistency and eight invalid variants")


def check_zip(path):
    with ZipFile(path) as bundle:
        files = [item.filename for item in bundle.infolist() if not item.is_dir()]
        require(sorted(files) == sorted(NAME + "/" + file for file in PACKAGE), "wrong ZIP layout")
        for file in PACKAGE:
            require(bundle.read(NAME + "/" + file) == (ROOT / file).read_bytes(), "ZIP mismatch " + file)
    print("PASS release bundle contents match this checkout")


def live_case(project, index):
    language, mode, prompt = CASES[index - 1]
    command = [os.environ.get("CLAUDE_BIN", "claude"), "-p", "--permission-mode", "dontAsk",
               "--settings", '{"disableAllHooks":true}', "--tools", "", "--strict-mcp-config",
               "--no-session-persistence", "--output-format", "stream-json", "--verbose",
               "--max-budget-usd", "0.45", "/" + NAME + " " + prompt]
    result = subprocess.run(command, cwd=project, capture_output=True, encoding="utf-8", timeout=120)
    events = [json.loads(line) for line in result.stdout.splitlines() if line.strip().startswith("{")]
    init = next((e for e in events if e.get("subtype") == "init"), {})
    final = next((e for e in events if e.get("type") == "result"), {})
    require(NAME in init.get("skills", []) or NAME in init.get("slash_commands", []),
            "Claude did not list the command. Check CLI version, settings and login.")
    require(not result.returncode and final and not final.get("is_error"),
            "Claude call failed. Check authentication, quota and CLI flags.")
    answer = final.get("result", "")
    print(f"\n{index}. {prompt}\n{answer}", flush=True)
    check_answer(answer, language, mode)
    if index == 1:
        check_promotion_claims(answer)
    print(f"PASS {language}/{mode} discovery and response shape")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="uses model credits")
    parser.add_argument("--case", type=int, choices=range(1, len(CASES) + 1))
    parser.add_argument("--bundle", type=Path, help="verify the contents of the release ZIP")
    args = parser.parse_args()
    if args.case and not args.live:
        parser.error("--case requires --live")
    offline()
    if args.bundle:
        check_zip(args.bundle)
    if not args.live:
        return
    with tempfile.TemporaryDirectory(prefix="12q-") as tmp:
        project = Path(tmp)
        target = project / ".claude" / "skills" / NAME
        for file in PACKAGE:
            (target / file).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / file, target / file)
        for i in ([args.case] if args.case else range(1, len(CASES) + 1)):
            live_case(project, i)


if __name__ == "__main__":
    main()
