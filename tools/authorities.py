"""Advanced governments for an empire with two ascension paths.

Each path's advanced government is an `advanced_authority_swap` whose trigger is a country
flag the path sets: Shroud (transcendent/corporeal) for psionics, cyber_*/synth_*/bio_* for
the other paths. Nothing clears the other path's flag, so a dual-path empire holds two, and
the engine picks among matching swaps by `weight` (none set in vanilla).

The once-only choice event (pda.1) sets `pda_government_psionic` or `pda_government_other`.
This module copies every path swap of the vanilla authorities into an extension of the
same authority (vanilla documents authorities as "extendable": a second `auth_x` adds
swaps), each copy also requiring the chosen flag and weighted above vanilla's. Every path
flag stays set, so nothing gated on one (telepath bonuses, advanced robo-modding) is lost.
"""

import re

from patch_engine import PatchError, block_end, top_level_blocks

OUT = "common/governments/authorities/pda_authorities.txt"
SOURCE = "common/governments/authorities/00_authorities.txt"

PSIONIC = "pda_government_psionic"
OTHER = "pda_government_other"
WEIGHT = "weight = { factor = 10 }"

_PSIONIC_TRIGGER = re.compile(r"\bis_(transcendent|corporeal)_authority\s*=\s*yes\b")
# also pda_has_other_government (pda_scripted_triggers.txt); a test keeps the two equal
OTHER_FLAGS = (
    "cyber_creed_advanced_government", "cyber_individualist", "cyber_collectivist",
    "cyber_hive_integrated", "cyber_hive_volitional", "synth_physical", "synth_virtual",
    "bio_purity", "bio_cloning", "bio_mutation",
)
_OTHER_FLAG = re.compile(r"\bhas_country_flag\s*=\s*(" + "|".join(OTHER_FLAGS) + r")\b")


def inner_blocks(text: str, start: int, end: int):
    """(key, start, end) of the blocks directly inside the block text[start:end]."""
    open_brace = text.index("{", start)
    inner = text[open_brace + 1 : end - 1]
    offset = open_brace + 1
    return [(k, s + offset, e + offset) for k, s, e in top_level_blocks(inner)]


def trigger_span(swap: str) -> tuple[int, int]:
    hits = [(s, e) for k, s, e in inner_blocks(swap, 0, len(swap)) if k == "trigger"]
    if len(hits) != 1:
        raise PatchError(f"swap with {len(hits)} trigger blocks:\n{swap}")
    return hits[0]


def classify(swap: str) -> str | None:
    """PSIONIC or OTHER for an ascension path's government, None for anything else."""
    s, e = trigger_span(swap)
    trigger = swap[s:e]
    if _PSIONIC_TRIGGER.search(trigger):
        return PSIONIC
    if _OTHER_FLAG.search(trigger):
        return OTHER
    return None


def preferred(swap: str, flag: str) -> str:
    """The swap, also requiring `flag`, weighted above the vanilla copy."""
    s, e = trigger_span(swap)
    # last, after vanilla's is_scope_valid guard
    body = swap[: e - 1].rstrip()
    swap = body + f"\n\t\t\thas_country_flag = {flag}\n\t\t}}" + swap[e:]
    return swap[:-1].rstrip() + f"\n\t\t{WEIGHT}\n\t}}"


def extensions(text: str) -> dict[str, list[str]]:
    """authority -> its path swaps, rewritten. Authorities with none are left out."""
    out = {}
    for key, s, e in top_level_blocks(text):
        if not key.startswith("auth_"):
            continue
        swaps = []
        for k, ss, se in inner_blocks(text, s, e):
            if k != "advanced_authority_swap":
                continue
            swap = text[ss:se]
            flag = classify(swap)
            if flag:
                swaps.append(preferred(swap, flag))
        if swaps:
            out[key] = swaps
    return out


def render(text: str, header: str) -> str:
    ext = extensions(text)
    kinds = {classify(s) for swaps in ext.values() for s in swaps}
    if kinds != {PSIONIC, OTHER}:
        raise PatchError(f"{SOURCE}: expected psionic and other path swaps, found {kinds}")
    parts = [header]
    for auth, swaps in ext.items():
        parts.append(f"{auth} = {{\n" + "\n\n".join(f"\t{s}" for s in swaps) + "\n}\n")
    return "\n".join(parts)
