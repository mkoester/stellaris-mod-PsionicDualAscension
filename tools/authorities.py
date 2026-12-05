"""Advanced governments for an empire with two ascension paths.

Each path's advanced government is a country flag (Shroud: transcendent/corporeal for
psionics; cyber_*/synth_*/bio_* for the others), and nothing clears the other path's. Two
layers read the flags: the authority swaps (`00_authorities.txt`: name and modifiers) and
the government types (`0[456]_*_governments.txt`: type and ruler title). Both pick among
matching entries by file order, which puts every other path before the Shroud's.

The once-only choice (events/pda_events.txt) sets `pda_government_psionic` or
`pda_government_other`. Every psionic entry here gets `NOT = { has_country_flag =
pda_government_other }`, every other-path entry the reverse, so only the chosen side can
match. Without a choice nothing changes. No flag is removed, so whatever a path's flag
gates beyond the government stays.

Tried first (2026-12-05): copies of the swaps with `weight = { factor = 10 }` in an
authority extension. In game the vanilla cybernetic swap still won.
"""

import re

from patch_engine import PatchError, block_end, top_level_blocks

PSIONIC = "pda_government_psionic"
OTHER = "pda_government_other"

# file -> (entries to read, the condition block inside each)
FILES = {
    "common/governments/authorities/00_authorities.txt": ("swaps", "trigger"),
    "common/governments/04_machine_age_governments.txt": ("types", "possible"),
    "common/governments/05_biogenesis_governments.txt": ("types", "possible"),
    "common/governments/06_shroud_governments.txt": ("types", "possible"),
}

_PSIONIC_TRIGGER = re.compile(r"\bis_(transcendent|corporeal)_authority\s*=\s*yes\b")
# also pda_has_other_government (pda_scripted_triggers.txt); a test keeps the two equal
OTHER_FLAGS = (
    "cyber_creed_advanced_government", "cyber_individualist", "cyber_collectivist",
    "cyber_hive_integrated", "cyber_hive_volitional", "synth_physical", "synth_virtual",
    "bio_purity", "bio_cloning", "bio_mutation",
)
# vanilla's scripted triggers that only test one of those flags
_OTHER_TRIGGERS = ("is_cyber_creed_advanced_government", "is_purity_authority",
                   "is_cloning_authority", "is_mutation_authority")
_OTHER = re.compile(
    r"\bhas_country_flag\s*=\s*(" + "|".join(OTHER_FLAGS) + r")\b"
    r"|\b(" + "|".join(_OTHER_TRIGGERS) + r")\s*=\s*yes\b"
)


def inner_blocks(text: str, start: int, end: int):
    """(key, start, end) of the blocks directly inside the block text[start:end]."""
    open_brace = text.index("{", start)
    inner = text[open_brace + 1 : end - 1]
    offset = open_brace + 1
    return [(k, s + offset, e + offset) for k, s, e in top_level_blocks(inner)]


def condition_span(text: str, start: int, end: int, key: str) -> tuple[int, int] | None:
    hits = [(s, e) for k, s, e in inner_blocks(text, start, end) if k == key]
    if len(hits) > 1:
        raise PatchError(f"{len(hits)} {key} blocks in:\n{text[start:end]}")
    return hits[0] if hits else None


def classify(condition: str) -> str | None:
    """PSIONIC or OTHER for a path's government, None for anything else."""
    if _PSIONIC_TRIGGER.search(condition):
        return PSIONIC
    if _OTHER.search(condition):
        return OTHER
    return None


def excluded_by(kind: str) -> str:
    """The choice flag that rules out a government of this kind."""
    return OTHER if kind == PSIONIC else PSIONIC


def entries(text: str, what: str):
    """(start, end) of each swap inside an authority, or each top-level government type."""
    for key, s, e in top_level_blocks(text):
        if what == "types":
            if key.startswith("gov_"):
                yield s, e
        elif key.startswith("auth_"):
            yield from ((ss, se) for k, ss, se in inner_blocks(text, s, e) if k == "advanced_authority_swap")


def rewrite(text: str, what: str, key: str) -> tuple[str, dict[str, int]]:
    """The file with each path government's condition excluding the other choice."""
    inserts = []  # (index of the condition's closing brace, line to add)
    counts = {PSIONIC: 0, OTHER: 0}
    for s, e in entries(text, what):
        span = condition_span(text, s, e, key)
        if span is None:
            continue
        kind = classify(text[span[0] : span[1]])
        if kind:
            counts[kind] += 1
            inserts.append((span[1] - 1, f"NOT = {{ has_country_flag = {excluded_by(kind)} }}"))
    for close, cond in sorted(inserts, reverse=True):
        line_start = text.rfind("\n", 0, close) + 1
        indent = text[line_start:close]
        if indent.strip():  # `trigger = { a = b }` on one line
            text = text[:close].rstrip() + f" {cond} " + text[close:]
        else:  # the last condition's line, then ours, then the closing brace
            body_end = len(text[:line_start].rstrip())
            text = text[:body_end] + f"\n{indent}\t{cond}\n" + text[line_start:]
    return text, counts


def render(files: dict[str, str], header: str) -> dict[str, str]:
    """rel path -> generated override, from rel path -> vanilla text (BOM kept)."""
    out, total = {}, {PSIONIC: 0, OTHER: 0}
    for rel, (what, key) in FILES.items():
        raw = files[rel]
        bom = "\ufeff" if raw.startswith("\ufeff") else ""
        text, counts = rewrite(raw.removeprefix("\ufeff"), what, key)
        if not any(counts.values()):
            raise PatchError(f"{rel}: no path government found")
        for k in total:
            total[k] += counts[k]
        out[rel] = bom + header + text
    if not all(total.values()):
        raise PatchError(f"expected psionic and other path governments, found {total}")
    return out
