"""Apply text patches inside one top-level block of a Clausewitz script file.

A patch names a block and replaces text inside it only. Anything that does not match
exactly as declared fails loudly, so a game update that moves an anchor is noticed
instead of silently shipping the vanilla text.
"""

import re
from dataclasses import dataclass


class PatchError(Exception):
    pass


@dataclass(frozen=True)
class Patch:
    file: str  # path relative to the game dir, e.g. "common/traits/04_species_traits.txt"
    block: str  # top-level key, or "id:<event id>" for an event block
    old: str
    new: str
    why: str
    count: int = 1  # how often `old` must occur inside the block


def _skip_to_eol(text: str, i: int) -> int:
    end = text.find("\n", i)
    return len(text) if end == -1 else end


def block_end(text: str, open_brace: int) -> int:
    """Index just past the brace matching the one at `open_brace`; skips comments and strings."""
    depth = 0
    i = open_brace
    while i < len(text):
        c = text[i]
        if c == "#":
            i = _skip_to_eol(text, i)
            continue
        if c == '"':
            close = text.find('"', i + 1)
            if close == -1:
                raise PatchError("unterminated string")
            i = close + 1
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise PatchError("unbalanced braces")


def top_level_blocks(text: str):
    """Yield (key, start, end) for every `key = { ... }` at depth 0."""
    i = 0
    pattern = re.compile(r'([A-Za-z0-9_.@:"-]+)\s*=\s*\{')
    while i < len(text):
        c = text[i]
        if c == "#":
            i = _skip_to_eol(text, i)
            continue
        if c.isspace():
            i += 1
            continue
        m = pattern.match(text, i)
        if m:
            end = block_end(text, m.end() - 1)
            yield m.group(1), m.start(), end
            i = end
            continue
        # a top-level assignment that is not a block (e.g. `namespace = x`, `@var = 1`)
        i = _skip_to_eol(text, i)


def find_block(text: str, block: str) -> tuple[int, int]:
    if block.startswith("id:"):
        event_id = re.escape(block[3:])
        id_re = re.compile(r"(?m)^\s*id\s*=\s*" + event_id + r"\s*(#.*)?$")
        # only the block's own header (before its first nested brace), not a nested `id =`
        def header_end(s: int, e: int) -> int:
            nested = text.find("{", text.index("{", s) + 1, e)
            return e if nested == -1 else nested

        hits = [(s, e) for _, s, e in top_level_blocks(text) if id_re.search(text, s, header_end(s, e))]
    else:
        hits = [(s, e) for k, s, e in top_level_blocks(text) if k == block]
    if len(hits) != 1:
        raise PatchError(f"block {block!r} found {len(hits)} times, expected once")
    return hits[0]


def old_pattern(old: str) -> re.Pattern:
    """`old` matches with any run of whitespace standing for any other (tabs vs spaces)."""
    tokens = old.split()
    if not tokens:
        raise PatchError("empty old text")
    core = r"\s+".join(re.escape(t) for t in tokens)
    # never match part of a longer key: trait_psionic must not hit trait_psionic_xyz
    head = r"(?<![\w.])" if re.match(r"\w", tokens[0]) else ""
    tail = r"(?![\w.])" if re.search(r"\w$", tokens[-1]) else ""
    return re.compile(head + core + tail)


def drop_pattern(old: str) -> re.Pattern:
    """Like old_pattern, plus the line's indentation and line break when `old` fills the line."""
    inner = old_pattern(old).pattern
    return re.compile(r"(?m)^[ \t]*" + inner + r"[ \t]*\n|" + inner)


def apply_patch(text: str, patch: Patch) -> str:
    start, end = find_block(text, patch.block)
    body = text[start:end]
    pattern = drop_pattern(patch.old) if patch.new == "" else old_pattern(patch.old)
    found = len(pattern.findall(body))
    if found != patch.count:
        raise PatchError(
            f"{patch.file} {patch.block}: expected {patch.count}x, found {found}x:\n{patch.old}"
        )
    return text[:start] + pattern.sub(lambda _m: patch.new, body) + text[end:]


def apply_patches(text: str, patches) -> str:
    for p in patches:
        text = apply_patch(text, p)
    return text
