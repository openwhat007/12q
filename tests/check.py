"""Offline checks by default. Only --live sends the synthetic cases to Claude Code."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "four-questions"
CASES = [
    ("zh", "four", "上周100人到店、20人购买，本周200人到店、30人购买。可以说促销成功了吗？"),
    ("en", "four", "Three sales reps forwarded 12 feature requests for bulk export. Should we add it to the next sprint?"),
    ("zh", "one", "AI 帮我写文章后阅读量上升了，但文字越来越不像我。只问一句。"),
    ("en", "one", "Just one question. Signups doubled, but paid upgrades stayed flat. Should we repeat the campaign?"),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_answer(text, language, mode):
    clean = re.sub(r"[*_`]", "", text.strip())
    chinese = re.search(r"[\u4e00-\u9fff]", clean)
    require(bool(chinese) == (language == "zh"), "unexpected language")
    count = len(re.findall("[?？]", clean))
    label = r"^(?:[-+>#\s]|\d+\.)*L([1-4])\b"
    if mode == "one":
        require(count == 1 and clean.endswith(("?", "？")), "expected just one question")
        require(not re.search(r"\bL[1-4]\b", clean), "unexpected levels in one-question mode")
        return
    levels = []
    for line in clean.splitlines():
        match = re.match(label, line)
        if match:
            levels.append(match.group(1))
            require(len(re.findall("[?？]", line)) == 1, "expected one question per level")
    require(levels == list("1234") and count == 4, "expected one L1–L4 sequence")
    prefix = "先问" if language == "zh" else "Start with"
    picks = re.findall(prefix + r"\s*L([1-4])", clean, re.I)
    require(len(picks) == 1, "expected a single priority")


def check_promotion_claims(text):
    """Catch two known overclaims. A human still needs to review causality."""
    for fragment in re.split(r"[。；，！？\n]", text):
        if re.search(r"不是|不能|无法|不代表|不等于|未必|并非|假设|假如|不能断言|是否|如果|不一定", fragment):
            continue
        require(not re.search(r"(?:多出|增加|增量|带来|新增|多了|多卖).{0,6}(?:10|十)\s*(?:单|笔订单)", fragment),
                "buyer difference reported as orders")
        require(not re.search(r"(?:上周|上期).{0,10}(?:20|二十).{0,12}(?:本周|这周).{0,6}(?:也|都|又|仍)", fragment),
                "unjustified repeat-buyer claim")


def offline():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    front = skill.split("---\n", 2)
    require(len(front) == 3 and not front[0], "invalid frontmatter delimiters")
    fields = dict(line.split(": ", 1) for line in front[1].splitlines())
    require(fields.get("name") == NAME and fields.get("description"), "wrong skill frontmatter")
    require(not re.search(r"(?m)^!\x60", skill), "unexpected shell injection directive")
    for file in ["README.md", "README.zh-CN.md", "examples/en.md", "examples/zh-CN.md", "tests/README.md"]:
        body = (ROOT / file).read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if not target.startswith(("https:", "#")):
                require((ROOT / file).parent.joinpath(target.split("#")[0]).is_file(), "missing " + target)
        if file.startswith("README"):
            require("openwhat007/four-questions.git" in body and "/four-questions " in body, file)
    check_promotion_claims("多了10位买家，不代表多了10单。")
    for claim in ["真正的增量只有10单。", "上周那20位买家本周也享受折扣。"]:
        try:
            check_promotion_claims(claim)
        except ValueError:
            continue
        raise ValueError("accepted an unsupported promotion claim")
    print("PASS two promotion regression checks and a qualified comparison")
    checked = 0
    for language, source in [("zh", "zh-CN"), ("en", "en")]:
        examples = (ROOT / "examples" / (source + ".md")).read_text(encoding="utf-8")
        for mode in ("four", "one"):
            cases = re.findall(r"<!-- " + mode + r" -->\n(.*?)\n<!-- end -->", examples, re.S)
            require(cases, "no example for " + language + "/" + mode)
            for text in cases:
                check_answer(text, language, mode)
                checked += 1
                broken = text.replace("L3", "L2") if mode == "four" else text + " " + text
                try:
                    check_answer(broken, language, mode)
                except ValueError:
                    continue
                raise ValueError("checker failed to reject a broken fixture")
    print(f"PASS metadata, local links, {checked} examples and {checked} negative controls")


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
    args = parser.parse_args()
    if args.case and not args.live:
        parser.error("--case requires --live")
    offline()
    with tempfile.TemporaryDirectory(prefix="four-questions-") as tmp:
        project = Path(tmp)
        target = project / ".claude" / "skills" / NAME
        target.mkdir(parents=True)
        shutil.copyfile(ROOT / "SKILL.md", target / "SKILL.md")
        require((target / "SKILL.md").read_bytes() == (ROOT / "SKILL.md").read_bytes(), "copy mismatch")
        print("PASS minimal project installation layout")
        if args.live:
            for i in ([args.case] if args.case else range(1, len(CASES) + 1)):
                live_case(project, i)


if __name__ == "__main__":
    main()
