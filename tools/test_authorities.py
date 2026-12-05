import re
import unittest
from pathlib import Path

from authorities import OTHER, OTHER_FLAGS, PSIONIC, WEIGHT, classify, extensions, render
from patch_engine import PatchError

SAMPLE = """# comment
auth_democratic = {
\telection_term_years = 10
\tadvanced_authority_swap\t= {
\t\tname = "auth_cyber_democratic_individualist"
\t\ttrigger = {
\t\t\tis_scope_valid = yes
\t\t\thas_country_flag = cyber_individualist
\t\t}
\t\tmodifier = { pop_cyborg_happiness = 0.2 }
\t}
\tadvanced_authority_swap = {
\t\tname = "auth_shroud_democratic_transcendent"
\t\ttrigger = {
\t\t\tis_transcendent_authority = yes
\t\t}
\t\tmodifier = { leader_lifespan_add = 20 }
\t}
}
auth_machine_intelligence = {
\tadvanced_authority_swap = {
\t\tname = "auth_neural_chorus"
\t\ttrigger = { has_country_flag = driven_neural_chorus }
\t}
}
"""


class Classify(unittest.TestCase):
    def test_kinds(self):
        swaps = extensions(SAMPLE)["auth_democratic"]
        self.assertEqual([classify(s) for s in swaps], [OTHER, PSIONIC])

    def test_flag_only_counts_inside_trigger(self):
        swap = 'advanced_authority_swap = {\n\ttrigger = { always = yes }\n\tmodifier = { x = 1 }\n\t# has_country_flag = synth_virtual\n}'
        self.assertIsNone(classify(swap))

    def test_prefix_flag_is_not_a_match(self):
        swap = "advanced_authority_swap = {\n\ttrigger = { has_country_flag = bio_purity_old }\n}"
        self.assertIsNone(classify(swap))


class Extensions(unittest.TestCase):
    def test_non_path_authorities_left_out(self):
        self.assertEqual(list(extensions(SAMPLE)), ["auth_democratic"])

    def test_copy_requires_choice_and_outweighs_vanilla(self):
        cyber, shroud = extensions(SAMPLE)["auth_democratic"]
        self.assertIn(f"has_country_flag = {OTHER}", cyber)
        self.assertIn(f"has_country_flag = {PSIONIC}", shroud)
        for swap in (cyber, shroud):
            self.assertTrue(swap.rstrip().endswith(f"{WEIGHT}\n\t}}"))
            self.assertEqual(swap.count("{"), swap.count("}"))

    def test_render_needs_both_kinds(self):
        only_cyber = SAMPLE.split("\tadvanced_authority_swap = {\n\t\tname = \"auth_shroud")[0] + "}\n"
        with self.assertRaises(PatchError):
            render(only_cyber, "# h\n")

    def test_render_wraps_each_authority(self):
        out = render(SAMPLE, "# h\n")
        self.assertTrue(out.startswith("# h\n"))
        self.assertIn("auth_democratic = {\n\tadvanced_authority_swap", out)
        self.assertNotIn("election_term_years", out)


class TriggerMatchesGenerator(unittest.TestCase):
    def test_other_government_flags(self):
        path = Path(__file__).parent.parent / "psionic_dual_ascension/common/scripted_triggers/pda_scripted_triggers.txt"
        text = path.read_text(encoding="utf-8")
        block = text[text.index("pda_has_other_government = {") :]
        block = block[: block.index("\n}")]
        self.assertEqual(re.findall(r"has_country_flag = (\w+)", block), list(OTHER_FLAGS))


if __name__ == "__main__":
    unittest.main()
