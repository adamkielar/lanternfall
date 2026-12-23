import unittest
from pathlib import Path


class EndOfRunResearchTests(unittest.TestCase):
    def test_five_minute_scenario_is_attributed_to_dated_issue(self):
        brief = Path(__file__).resolve().parents[1] / "docs" / "research" / "3-permadeath-or-checkpoints.md"
        evidence = brief.read_text(encoding="utf-8").split("## Evidence\n", 1)[1].split("\n## ", 1)[0]
        paragraphs = "\n".join(" ".join(paragraph.split()) for paragraph in evidence.split("\n\n"))
        self.assertRegex(
            paragraphs,
            r"(?m)^\*\*Read \(\d{4}-\d{2}-\d{2}\):\*\* .*"
            r"\]\(https://github\.com/adamkielar/lanternfall/issues/3(?:#[^)\s]+)?\).*five-minute",
        )
