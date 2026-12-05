import unittest

from patch_engine import Patch, PatchError, apply_patch, find_block, top_level_blocks

SAMPLE = """@var = 3
namespace = demo
# a = { comment braces } }
trait_a = {
\topposites = { "trait_b" }
\tdesc = "has { brace"
}
trait_b = {
\topposites = { "trait_a" }
}
country_event = {
\tid = demo.1
\ttrigger = { has_trait = trait_a }
}
country_event = {
\tid = demo.10
\tafter = { country_event = { id = demo.1 } }
\ttrigger = { has_trait = trait_a_long }
}
"""


def patch(block, old, new, count=1):
    return Patch("f.txt", block, old, new, "test", count)


class TopLevelBlocks(unittest.TestCase):
    def test_keys_skip_comments_strings_and_plain_assignments(self):
        keys = [k for k, _, _ in top_level_blocks(SAMPLE)]
        self.assertEqual(keys, ["trait_a", "trait_b", "country_event", "country_event"])

    def test_event_block_by_exact_id(self):
        start, end = find_block(SAMPLE, "id:demo.1")
        self.assertIn("demo.1\n", SAMPLE[start:end])
        self.assertNotIn("demo.10", SAMPLE[start:end])

    def test_missing_block_fails(self):
        with self.assertRaises(PatchError):
            find_block(SAMPLE, "trait_c")


class ApplyPatch(unittest.TestCase):
    def test_replaces_only_inside_named_block(self):
        out = apply_patch(SAMPLE, patch("trait_a", 'opposites = { "trait_b" }', ""))
        self.assertNotIn('opposites = { "trait_b" }', out)
        self.assertIn('opposites = { "trait_a" }', out)

    def test_drop_removes_whole_line(self):
        out = apply_patch(SAMPLE, patch("trait_a", 'opposites = { "trait_b" }', ""))
        self.assertIn('trait_a = {\n\tdesc', out)

    def test_drop_inside_a_line_keeps_the_line(self):
        out = apply_patch(SAMPLE, patch("id:demo.1", "has_trait = trait_a", ""))
        self.assertIn("trigger = {  }", out)

    def test_whitespace_insensitive(self):
        out = apply_patch(SAMPLE, patch("trait_b", 'opposites  =\n{ "trait_a"   }', "x = y"))
        self.assertIn("x = y", out)

    def test_word_boundary(self):
        # demo.10 holds trait_a_long only, which must not count as trait_a
        with self.assertRaises(PatchError):
            apply_patch(SAMPLE, patch("id:demo.10", "has_trait = trait_a", "x"))

    def test_wrong_count_fails(self):
        with self.assertRaises(PatchError):
            apply_patch(SAMPLE, patch("trait_a", "trait_b", "x", count=2))

    def test_replacement_with_backslash_is_literal(self):
        out = apply_patch(SAMPLE, patch("trait_b", '"trait_a"', r'"a\1"'))
        self.assertIn(r'"a\1"', out)


if __name__ == "__main__":
    unittest.main()
