# Psionic Dual Ascension

Stellaris mod (game **4.6.x**), started 2026-12-05. **0.1.0 alpha public on both stores
(2026-12-05)**, built from 4.6.1; 0.1.1, built from 4.6.2, on both stores 2026-12-09 (`PUBLISHING.md`). In game (4.6.2 beta,
2026-12-05, run A): psionic → cybernetic works end to end, and the Shroudwalker and Mindwardens gates hold (checks
A–H, `docs/test-runs.md`). Every
empire may hold **psionic ascension plus one other path**, in either order. Empires forced into
psionics (Shroudwalker Apprentice, Endbringers, the Chosen civics, the Entropy Drinkers civics,
liberated Shroud-Forged) get one fitting second path. Psionics then co-exists with the other path:
no trait, leader trait, tree, agenda or job of one is blocked or stripped by the other. Inspired by
the Workshop mod "Psionics for All" (3264477407, 3.14), nothing copied. Workspace context:
`../AGENTS.md`.

Conventions, as in the sibling mods:
- Only `psionic_dual_ascension/` ships; the top level is dev material. Register it with
  `scripts/link-mod.sh stellaris-mod-PsionicDualAscension/psionic_dual_ascension` from the
  workspace root, launcher closed.
- Prefix every own key, trigger and loc key with `pda_`.
- `tools/check.sh` runs the unit tests and `build.py --check`; run it after any change to `tools/`.

## The rules (the user's decisions, 2026-12-05)

- **Psionic + exactly one other path.** Two non-psionic paths stay exclusive, as in vanilla.
- **Either order.**
- **The second path** needs the first path's tradition tree finished (any `tr_*_finish` of an
  ascension tree), no ascension situation running, and one perk more than vanilla asks for the first
  path: `num_ascension_perks > 2`, or `> 3` for a synthetic empire going psionic (vanilla `> 2`).
  The tree slot check stays vanilla's.
- **All empire types:** hive (genetic or organo-machine + psionic), machine (Synthetic Age +
  Interdimensional Processing), assimilator.
- **Forced-psionic empires** get whatever their empire type allows, **except Synthetic Evolution**:
  turning the whole species into robots breaks their bond with the Shroud (the lore cut). For them
  psionic is necessarily the first path: `pda_psionic_first` counts Entropy Drinkers too, whom
  vanilla's `has_psionic_ascension` misses.
- **Forced-other-path empires** (Cybernetic Creed, Augmentation Bazaars, Synthetic Fertility,
  Wilderness, Evolutionary Predators, cyberized Unplugged) get psionic as their second path.
  **Mindwardens, Natural Design and Ratlings stay as in vanilla.**
- **Synthetic + psionic needs Shroud DLC**: psionic pops that become synths keep it as
  `trait_robot_(latent_)psionic`, which only Shroud has for robots.

## Why whole files

The workspace rule (`../AGENTS.md`, Mods): never redefine a vanilla object under another file name;
for buildings that left freed memory behind and crashed 4.6.0. Whether traits, perks, effects or
events share the problem is unmeasured, so every changed vanilla file is overridden **whole, under
its vanilla path**, never by key. First load (4.6.2 beta, 2026-12-05): no `already exists` line and no parse error from any of
the 26 files in `error.log`. The cost: any other mod overriding one of these files conflicts
(All Ascension Paths, Psionics for All, most "Traditions" mods).

The overrides are **generated**, never edited by hand: `tools/build.py --game-dir <install or
snapshot export>` copies each file and applies `tools/patches.py`. Each patch names its block (a
top-level key, or `id:<event>`), the old text (whitespace-insensitive, whole words) and the reason.
It must match exactly as often as declared (once by default), or the build stops. The loc
replacements (`localisation/english/replace/pda_replace_l_english.yml`) are generated the same way
from the vanilla strings. Hand-written: `common/scripted_triggers/pda_scripted_triggers.txt`,
`common/scripted_effects/pda_scripted_effects.txt`, `events/pda_events.txt`,
`common/on_actions/pda_on_actions.txt`, `localisation/english/pda_l_english.yml`, `descriptor.mod`.

## What is patched, and why

`tools/patches.py` is the full list with a reason per patch. In short:

- **Gates:** the seven path perks (`00_ascension_paths.txt`): `has_psionic_ascension = no` becomes
  `pda_second_path_after_psionic`; Mind over Matter's "no other path" checks become
  `pda_psionic_as_second_path`. The forced-locks come off (Synthetic Evolution keeps them), and so
  do the non-Shroud cyborg exclusion and, with Shroud, the `trait_mechanical` one. Also the
  ascension tradition categories, the ascension council agendas, `can_harvest_dna`/`_parts`, and
  the weights of the psionic destiny traits (`truth_seeker`, `shroud_preacher`).
- **Trait opposites:** `trait_cybernetic` ↔ `trait_(latent_)psionic`, `trait_robot_digital_1/2` ↔
  `trait_robot_(latent_)psionic`. Leader psionic, all Chosen traits and `governor_psionic_communion`
  against cyborg, limited cyborg, ritualistic implants and synthetic. Cyborg ↔ synthetic and
  erudite ↔ cyborg/synthetic stay (two non-psionic paths).
- **Effects that stripped the other path:** the three cyber species effects and both
  `cyberize_leaders_*` keep psionic. `set_synth_origin_traits_effect` adds the robot psionic trait
  (Shroud). `update_leader_after_modification` gives the psionic leader trait outside its
  one-match `switch`, so it adds to erudite / cyborg / virtual / synthetic.
- **Assimilation:** cyborg assimilation (200/210) keeps psionic traits, psionic assimilation
  (300/310) keeps cybernetic ones. The two "will be removed" living-standard tooltips say so. Hive
  ego assimilation still removes psionics (vanilla lore, not a path conflict).
- **Both assimilation traditions** (`pda_dual_assimilator`, the user's wish 2026-12-08): one pass
  gives organic species both traits, whichever of the two living standards they are on; robots
  under psionic assimilation (Shroud) keep vanilla's psionic-only pass (`TYPE = pda_robot_psionic`).
  Before, the second pass was blocked cyborg-first: the citizenship's `allow` is a first-match
  chain whose cyborg branch (it refuses cyborg species) comes before the psionic one, so a
  cyborg species showed Assimilation greyed out, "Only fully organic species" (seen in game). The
  patch lets a non-psionic cyborg species through that branch when the empire has psionic
  assimilation (`00_citizenship_types.txt`, a whole-file override for one hunk). The
  assimilation species is cached per source species and empire (`create_assimilation_species`):
  pops assimilated before the second tradition went to a one-trait species, and the rest of
  that source species follows them there. Untested in game.
- **Follow-ons:** `utopia.2509` gives erudite to a psionic species; the psionic army accepts
  `trait_robot_psionic` pops. Telepath jobs need no patch: they test the species trait, which now
  stays.

Not patched, deliberately: leader spawn order (`on_leader_spawned` runs cyborg/synthetic before
psionic; with the opposites gone both apply), `utopia.2551`/`synth.3` (they add the synthetic
leader trait without removing psionic), psionic tech weights (weight only).

## Advanced governments (the user's decisions, 2026-12-05)

Each path's advanced government is a country flag (`transcendent_government`/`corporeal_government`
for psionics; `cyber_*`, `synth_*`, `bio_*` for the others), and nothing clears the other path's.
With two flags, both layers that read them (the authority swaps in `00_authorities.txt`, the
government types in `0[456]_*_governments.txt`) take the first match in file order, which puts
every other path before the Shroud. Seen in game: with both flags, "Democratic Concurrency".
Found through All Ascension Paths, which offers an edict to switch.

- **A real choice: the chosen government only.** The losing government's flags are removed
  (`pda_remove_*_government`, `common/scripted_effects/pda_scripted_effects.txt`). Every effect
  of the trees stays; the losing government's bonuses go. Everything these flags gate is
  advertised by the government itself (the offer events' tooltips and the authorities'
  descriptions, 4.6.2): the cyber edicts, Interlink, Cyberdome; backup clones and clone-vat
  bonuses (Cloning), adapted habitability and the terraform links (Mutation), the Genetic Purist
  leaders (Purity), the advanced robot traits (synthetic physical: "Unlocks Advanced Traits for
  Species Modification"); the telepath bonuses, Psionic Choir and Psionic Offices (Shroud).
  Where a government upgrades a tradition (the biogenesis tradition swaps), the tradition falls
  back to its plain version. One-time effects of the government's own event stay (a relic,
  clones already made, an enabled Interlink faction left empty).
- **Decided once, only on a real conflict, final** (no edict: vanilla never lets you choose
  again). If the first path's government was declined, there is one flag and nothing to decide.
  If the second government came with a "keep our government" option (psionic `shroud.7120/7121`,
  synthetic `synth.1505`) and was accepted, that was the choice: it wins without asking. Only a
  forced second government (cybernetic, genetic) asks (`pda.1`). `pda.2` runs monthly: notes
  which government came first, resolves, and after the choice removes the losing side's flags
  if they come back (vanilla copies an overlord's onto its subjects, `action.231`). The Shroud
  songs that lead to its government run once per game (`shroud_songs_started`).
- **Seen in game** (2026-12-05, `docs/test-runs.md`): a forced second government asks, and the
  Shroud answer removes the cybernetic flag; an accepted Shroud government as the second wins
  without asking.
- **No override.** Rejected (2026-12-05): keeping both flags and making the chosen government
  win, first by weighted swap copies in an authority extension (failed in game: the vanilla
  cybernetic swap still won), then by trigger exclusions in the four government files (worked in
  principle, but four more overrides, and both governments' bonuses kept: not a real choice).
- AAP's other repairs (edicts restoring lost traits) we do not need: we keep the traits at the
  source. AAP also lets the Beholder's psi inoculation (`decision_psi_inoculate_pops`) take
  cyborgs, but only in the decision, not in `paragon.50`: left as vanilla.
- CWTools: 535 findings (528 before, +7: the three `bio_*` flags in the trigger and the
  effect, which the rules do not know, and `pda_events.txt`'s Shroud sound, newer than them).
- CWTools after dual assimilation (2026-12-08, 4.6.2 beta): 573 (+38): 17 in the copied
  citizenship file, all vanilla keys newer than the rules; 15 loc concept links; 6 more
  `inline_script` errors, the same finding CWTools gives every vanilla `assimilation/run` call.

## Interactions left as vanilla (the user's decisions, 2026-12-05)

- **Mindwardens get nothing extra.** Everything they have is aimed at psionic empires: the
  origin's `damage_vs_psionic_empires_mult`/`evasion_…` 0.25, `mindwarden_defense_modifier`
  (damage 0.5), aura immunity, a Shroud building (+0.05). With this mod far more empires are
  psionic, which is their buff. Open: whether the engine counts a second-path psionic empire as
  "psionic" for those modifiers (hover a Mindwarden fleet's stats against one in game). A second
  non-psionic path for them was rejected: it breaks "two non-psionic paths stay exclusive".
- **Spiritualist faction:** psionics fulfils "Psionic Pursuit", The Flesh is Weak still
  triggers "Flesh is Strong" (-15, -5 under limited standards;
  `inline_scripts/pop_faction_types/demands/traditionalist.txt`). The price of the pair, kept.

## What else reads the ascension path (scan of 4.6.2, 2026-12-05)

Every check of a path perk, `has_*_ascension`, `is_cyborg_empire`, `is_synthetic_empire` or
`has_ascension_path` outside our overrides was read for a negation (a dual-path empire locked
out) or a first-match chain (only one path counted). None needs a patch:

- **Opinion, federations, subjects:** no path-versus-path opinion exists. Natural Design dislikes
  any ascended empire, Cybernetic Creed has opinions of cyborgs, Determined Exterminators treat
  cyborgs as machines: all keyed on the state, not the combination. Federation events only test
  `is_synthetic_empire`; federation cohesion is ethics. Overlord holdings test
  `has_ascension_path` (any path); the Shroudwalker spy network runs faster for psionic empires.
- **Events, anomalies, dig sites, first contact, astral rifts:** synthetic-empire flavour (picture,
  sound, desc) and psionic bonus options (toxoids.7065.B, the God Ray planet killer). A desc list
  that picks the first match (`paragon.6000`) shows one path's text: flavour only.
- **Lost content, accepted:** the Shroudwalker enclave's psionic-theory help (`enclave.405.h`,
  `overlord_enclaves_events.txt`) is refused to an empire with another path. The tech is still
  researchable, and overriding that large file would conflict with far more mods.
- **Clone army** (`clones.23`): a tooltip, not an effect.
- **Entropy Drinkers added mid-game by civic swap** after a non-psionic path (vanilla allows it
  with `tech_psionic_theory`): `pda_psionic_first` then treats psionics as the first path while
  the other is already held. Untested edge case.

## Game updates

After an update: `../stellaris-upstream/keydiff.py`, then `tools/build.py --game-dir <new>`. A
patch that stops on "expected 1x, found 0x" names the block to re-read; fix the patch, never
loosen the matching. Then diff each generated file against the new vanilla file: only our hunks
may differ (`docs/test-runs.md` has the command). A release is built from the public game
(`snapshot.py export`), so no beta content ships. While a beta is open there are two builds:
`main` holds the released one (public game), the `open-beta` worktree
(`../worktrees/stellaris-mod-PsionicDualAscension@open-beta`) the one built from the installed
beta, with its own version. Test in the worktree's copy (`slink` it), and change patches and
hand-written files on `main`, then merge them in and rebuild there. Before a release built from
an older game, diff the overridden vanilla files between the two versions: a whole-file override
freezes them, and 4.6.1's `00_scripted_effects.txt` lacks an effect 4.6.2's events call
(`PUBLISHING.md`).

## Static check

`scripts/cwtools_check.py stellaris-mod-PsionicDualAscension/psionic_dual_ascension --game-dir …
--rules …` (2026-12-05, game 4.6.2 beta): 528 findings, of which 519 are vanilla's own in the
copied files (the same check on unpatched copies gives 519) and 9 are the pre-4.6 rules not knowing
the loc concept links `['concept_…']` that vanilla itself uses. Compare against such a baseline,
not against zero.

## Test runs

Checklist and results: `docs/test-runs.md`. Run A passed checks A–H (2026-12-05); checklist items
3–7 and Machine Chosen are open. Read `error.log` after the first launch with any new or changed trigger. A trigger
called in the wrong scope only shows there ("Wrong scope for trigger", at load time), and in the
perk screen it just never blocks: vanilla's `has_ascension_situation_ongoing` is a situation
trigger, wrapped in `any_situation` (fixed 2026-12-05). It also misses the psionic situations
(`situation_breach_shroud`, `_endbringers`), which `pda_second_path_ready` lists itself (run A,
check G; seen in game 2026-12-05).
