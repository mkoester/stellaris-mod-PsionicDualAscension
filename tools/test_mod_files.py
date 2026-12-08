"""Checks on the hand-written mod files that tools/build.py does not generate."""

import re
import unittest
from pathlib import Path

MOD = Path(__file__).resolve().parent.parent / "psionic_dual_ascension"


def block(rel: str, key: str) -> str:
    text = (MOD / rel).read_text(encoding="utf-8-sig")
    start = text.index(f"\n{key} = {{")
    return text[start : text.index("\n}", start)]


class OtherGovernmentFlags(unittest.TestCase):
    def test_trigger_and_removal_name_the_same_flags(self):
        tested = re.findall(r"has_country_flag = (\w+)", block(
            "common/scripted_triggers/pda_scripted_triggers.txt", "pda_has_other_government"))
        removed = re.findall(r"remove_country_flag = (\w+)", block(
            "common/scripted_effects/pda_scripted_effects.txt", "pda_remove_other_government"))
        self.assertEqual(tested, removed)
        self.assertEqual(len(tested), 10)


class DualAssimilation(unittest.TestCase):
    def test_every_trigger_the_patches_call_is_defined(self):
        from patches import DUAL_ASSIMILATION
        defined = set(re.findall(r"(?m)^(\w+) = \{", (
            MOD / "common/scripted_triggers/pda_scripted_triggers.txt").read_text(encoding="utf-8-sig")))
        text = "\n".join(p.new for p in DUAL_ASSIMILATION)
        called = {f"has_{t}_assimilation_living_standard" for t in re.findall(r"TYPE = (pda_\w+)", text)}
        called |= set(re.findall(r"\b(pda_\w+) = yes", text))
        self.assertTrue(called)
        self.assertLessEqual(called, defined)


if __name__ == "__main__":
    unittest.main()
