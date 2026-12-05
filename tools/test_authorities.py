import re
import unittest
from pathlib import Path

from authorities import FILES, OTHER, OTHER_FLAGS, PSIONIC, classify, render, rewrite
from patch_engine import PatchError

AUTHORITIES = """# comment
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
\t\ttrigger = { is_transcendent_authority = yes }
\t}
}
auth_machine_intelligence = {
\tadvanced_authority_swap = {
\t\tname = "auth_neural_chorus"
\t\ttrigger = { has_country_flag = driven_neural_chorus }
\t}
}
"""

TYPES = """@w = 10000
gov_bio_democratic_phenotypical_autonomy = {
\tpossible = {
\t\tis_democratic_authority = yes
\t\tis_purity_authority = yes
\t}
\tweight = { base = @w }
}
gov_storm = {
\tpossible = { has_origin = origin_storm_chasers }
}
"""


class Classify(unittest.TestCase):
    def test_kinds(self):
        self.assertEqual(classify("is_corporeal_authority = yes"), PSIONIC)
        self.assertEqual(classify("has_country_flag = synth_virtual"), OTHER)
        self.assertEqual(classify("is_mutation_authority = yes"), OTHER)
        self.assertIsNone(classify("has_country_flag = driven_neural_chorus"))

    def test_prefix_flag_is_not_a_match(self):
        self.assertIsNone(classify("has_country_flag = bio_purity_old"))


class Rewrite(unittest.TestCase):
    def test_swaps_exclude_the_other_choice(self):
        out, counts = rewrite(AUTHORITIES, "swaps", "trigger")
        self.assertEqual(counts, {PSIONIC: 1, OTHER: 1})
        self.assertIn(
            "\t\t\thas_country_flag = cyber_individualist\n"
            f"\t\t\tNOT = {{ has_country_flag = {PSIONIC} }}\n\t\t}}", out)
        self.assertIn(f"trigger = {{ is_transcendent_authority = yes NOT = {{ has_country_flag = {OTHER} }} }}", out)

    def test_everything_else_untouched(self):
        out, _ = rewrite(AUTHORITIES, "swaps", "trigger")
        back = re.sub(r"\n\t*NOT = \{ has_country_flag = pda_\w+ \}(?=\n)", "", out)
        back = re.sub(r" NOT = \{ has_country_flag = pda_\w+ \}", "", back)
        self.assertEqual(back, AUTHORITIES)

    def test_types(self):
        out, counts = rewrite(TYPES, "types", "possible")
        self.assertEqual(counts, {PSIONIC: 0, OTHER: 1})
        self.assertIn(f"is_purity_authority = yes\n\t\tNOT = {{ has_country_flag = {PSIONIC} }}\n\t}}", out)
        self.assertIn("possible = { has_origin = origin_storm_chasers }", out)


class Render(unittest.TestCase):
    def files(self, authorities=AUTHORITIES):
        vanilla = {rel: TYPES for rel in FILES}
        vanilla["common/governments/authorities/00_authorities.txt"] = "﻿" + authorities
        return vanilla

    def test_header_after_bom(self):
        out = render(self.files(), "# h\n")
        self.assertTrue(out["common/governments/authorities/00_authorities.txt"].startswith("﻿# h\n"))

    def test_needs_both_kinds(self):
        no_shroud = AUTHORITIES.replace("is_transcendent_authority", "is_scope_valid")
        with self.assertRaises(PatchError):
            render(self.files(no_shroud), "# h\n")


class TriggerMatchesGenerator(unittest.TestCase):
    def test_other_government_flags(self):
        path = Path(__file__).parent.parent / "psionic_dual_ascension/common/scripted_triggers/pda_scripted_triggers.txt"
        text = path.read_text(encoding="utf-8")
        block = text[text.index("pda_has_other_government = {") :]
        block = block[: block.index("\n}")]
        self.assertEqual(re.findall(r"has_country_flag = (\w+)", block), list(OTHER_FLAGS))


if __name__ == "__main__":
    unittest.main()
