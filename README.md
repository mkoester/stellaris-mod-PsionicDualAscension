# Psionic Dual Ascension

A Stellaris mod (game **4.6.x**), in development. Every empire may hold **psionic ascension plus
one other ascension path**, in either order, and the two work together: cyborgs stay psionic,
psionic synths keep their powers, leaders carry both traits, and neither path's tree, agendas or
jobs are locked by the other.

- The second path opens once the first path's tradition tree is finished and the empire holds
  three ascension perks (four for a synthetic empire going psionic).
- Hives, machines and assimilators too (psionic with Shadows of the Shroud).
- Empires bound to psionics (Shroudwalker Apprentice, Endbringers, Chosen, Entropy Drinkers,
  liberated Shroud-Forged) take psionics first, then one fitting path, but never Synthetic
  Evolution. Empires bound to another path (Cybernetic Creed, Synthetic Fertility, Wilderness, …)
  may add psionics second. Mindwardens and Natural Design stay as they are.
- Psionic synths need Shadows of the Shroud.
- With two advanced governments earned, the empire chooses once which one rules, unless the
  second came with the choice to refuse it. The other government's bonuses are lost; both
  tradition trees keep all their effects.

Overrides whole vanilla files (ascension perks, ascension tradition categories, council agendas,
traits, conversion effects, assimilation events, citizenship types): incompatible with other mods that change them,
such as All Ascension Paths. Inspired by "Psionics for All".

## Layout

- `psionic_dual_ascension/`: the mod (only this folder ships). Most of it is generated.
- `tools/build.py`: generates the overrides from a game install; `tools/patches.py` lists every
  change with its reason; `tools/check.sh <game dir>` runs the tests and checks the generated files
  are current.
- `AGENTS.md`: the rules and why; `docs/test-runs.md`: the in-game checklist.

Bugs and feedback: the [psionic-dual-ascension forum on Discord](https://discord.gg/J2pkDkYnmq).

Unofficial fan project, not affiliated with Paradox Interactive. Stellaris and its game data are
Paradox's.
