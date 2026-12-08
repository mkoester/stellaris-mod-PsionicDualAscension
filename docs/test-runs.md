# Test runs

Linux only, game 4.6.2 (beta until public). Before planning a test game read
`../../docs/vanilla-behaviour.md`. Console: `activate_ascension_perk <ap_…>`,
`activate_tradition <tr_…>` (the tree appears without its `_adopt`), `research_technology
<tech>`, `event devtools.6` (resources and unity). `activate_ascension_perk` probably skips
`possible`: test the gates by clicking the perk in the UI, with free perk slots, not by console.

Check the generated files against vanilla (only our hunks may differ):

```
G=~/.local/share/Steam/steamapps/common/Stellaris
cd psionic_dual_ascension && for f in $(find common events -name '*.txt' ! -name 'pda_*'); do
  diff -u <(sed 's/^\xef\xbb\xbf//' $G/$f) <(sed '1s/^\xef\xbb\xbf//' $f | tail -n +3); done
```

## Checklist

Load: `error.log` has no `already exists` line for any of our files and no new parse error.

1. Regular empire, genetic first: Mind over Matter is offered but refused until the genetic tree
   is finished and 3 perks are held; then taken; the psionic tree adopts next to genetics.
2. Regular empire, psionic first → Flesh is Weak: after cyberization the main species has both
   `trait_cybernetic` and `trait_psionic`; leaders have cyborg + psionic; telepath jobs filled.
3. Genetic + psionic: an erudite species' new leader gets erudite and psionic.
4. Synthetic Evolution → psionic (Shroud): the perk shows as Interdimensional Processing; synths
   are robot-psionic; psionic armies recruitable.
5. Psionic → Synthetic Evolution: synths keep the robot psionic trait.
6. Hive: organo-machine + psionic. Machine: Synthetic Age (virtuality) + psionic.
7. Assimilator with both traditions (cyborg + psionic assimilation): a cyborg, non-psionic
   species can be set to Assimilation (was greyed out, "Only fully organic", 2026-12-08); an
   organic species on either living standard ends with `trait_cybernetic` **and**
   `trait_psionic` after one pass; pops per month as the tooltip says; a robot species under
   psionic assimilation (Shroud) gets psionic only; `error.log` clean.
8. Shroudwalker Apprentice: after the psionic tree, Engineered Evolution and Flesh is Weak are
   offered, Synthetic Evolution is not. Machine Chosen: Synthetic Age offered.
9. Mindwardens: Mind over Matter still absent. Natural Design: nothing.
10. Two non-psionic paths are still exclusive.
11. Mindwardens against a second-path psionic empire (e.g. cybernetic → psionic): a Mindwarden
    fleet's combat stats show "Damage to Psionic Empires" against it (`AGENTS.md`, Interactions).
12. Governments (`AGENTS.md`, Advanced governments): the first government declined → no
    question; a refusable second accepted → it wins unasked; a forced second → `pda.1` asks
    once, and the answer sticks (government name and type); the losing government's flags are
    gone from the save.

## Run A (planned 2026-12-05): psionic → cybernetic, Shroudwalker, Mindwardens

Covers checklist items 2, 8 (Shroudwalker half), 9 (Mindwardens half), 10 and the load check.
Later runs: genetic → psionic (3), synthetic (4, 5), hive/machine (6), assimilator (7), Machine
Chosen (8).

How it is staged (read in the 4.6.2 files):
- Perk slots come from the trees' `_finish` traditions (`ascension_perks_add = 1` on
  `tr_discovery_finish` and the like), so console-finishing base trees opens slots.
- Filler perks go in by console (`activate_ascension_perk`). It adds a perk even with no free
  slot (`../../docs/vanilla-behaviour.md`). **The path perks are always picked in the UI**,
  because only the UI checks `possible`.
- `tr_psionics_shroud_adopt` fires `shroud.2750` on adoption (latent psionic, then the Breach the
  Shroud situation), so the psionic tree is adopted in the UI, never by console. The same goes for
  the cybernetics tree, which starts cyberization.

**Setup.**
- Game and launcher closed:
  ```
  sempire apply pda-run-a
  splay apply 4-6-pda-test
  ```
- Empire set `pda-run-a` (the store's `empire-designs/`):
  - **PDA Psi**: you play it. Regular, fanatic spiritualist.
  - **PDA Walker**: Shroudwalker Apprentice, forced spawn.
  - **PDA Warden**: Mindwardens, forced spawn.
- Galaxy: tiny, 2 AI empires, no fallen empires, no marauders, crises off.
- In the empire list, check that Walker and Warden show as forced to spawn (`spawn = "always"`
  is the first use of that value), and that each design opens in the designer without a warning.

1. Load check. In the main menu, before starting the game, tell me: I read `error.log` (no
   `already exists`, no error naming one of our files).
2. Day 1, paused:
   ```
   debugtooltip
   activate_tradition tr_discovery_finish
   activate_tradition tr_expansion_finish
   activate_tradition tr_prosperity_finish
   activate_tradition tr_harmony_finish
   activate_ascension_perk ap_technological_ascendancy
   activate_ascension_perk ap_one_vision
   research_technology tech_psionic_theory
   research_technology tech_integrated_cybernetics
   ```
   **Check A:** the perk screen shows a free slot. Mind over Matter, Engineered Evolution, Flesh is
   Weak and Synthetic Evolution can all be picked (first path, vanilla rules). Screenshot.
3. Pick **Mind over Matter** in the UI. **Check B:** the other three paths are listed but refused,
   with "Requires the tradition tree of the first Ascension Path to be finished". Hover one and
   take a screenshot.
4. `event devtools.6` as often as needed, then adopt the **Psionics** tree in the UI. Expect
   `shroud.2750`, latent psionic on the species, and Breach the Shroud starting (in game:
   "Psionic Ascension"). Great Awakening needs the situation at stage II (seen 2026-12-05), so
   steps 4 and 5 interleave: push the situation, buy, push again.
5. Advance the situation until the species is **Psionic** (F6), repeating as needed:
   ```
   effect add_situation_progress = 500
   ```
   **Check C:** Flesh is Weak, Engineered Evolution and Synthetic Evolution can now be picked. The
   empire holds 3 perks, `> 2`.
6. Pick **Flesh is Weak**. **Check D (item 10):** Engineered Evolution and Synthetic Evolution
   are now gone.
7. Adopt the **Cybernetics** tree in the UI. Cyberization starts. Do **not** push it to the end
   at once: its pops convert only through `cyber.3`, which runs only while an Augmentation Center
   is active (`../../docs/vanilla-behaviour.md`). Order:
   - Unpause until stage II's event (`cyber.200`) unlocks the Augmentation Center and pauses the
     situation. `add_situation_progress` may push to stage II.
   - `instant_build`, then build an Augmentation Center on the capital.
   - Push the rest with `add_situation_progress`, then unpause about a month so the conversion
     events run.

   **Check E (item 2):**
   - the main species shows **Cybernetic and Psionic** (F6);
   - leaders show **cyborg and psionic** (F5);
   - a leader recruited afterwards gets both.

   Manual save `pda-a-dual`.
8. **PDA Walker:** hover its empire with `debugtooltip` to get its id, then:
   ```
   play <walker id>
   activate_tradition tr_discovery_finish
   activate_tradition tr_expansion_finish
   activate_tradition tr_prosperity_finish
   activate_ascension_perk ap_technological_ascendancy
   activate_ascension_perk ap_one_vision
   research_technology tech_psionic_theory
   ```
   **Check F:** Mind over Matter is absent (vanilla: the tree comes free). Synthetic Evolution is
   absent too (the lore cut). Engineered Evolution and Flesh is Weak are refused, because the tree
   is not finished.

   Then `event devtools.6`, adopt the Psionics tree in the UI, and finish it. **Check G:** both are
   still refused, now with "Requires three other Ascension Perks" (2 held). Then:
   ```
   activate_ascension_perk ap_executive_vigor
   ```
   Now both can be picked.
9. **PDA Warden:**
   ```
   play <warden id>
   activate_tradition tr_discovery_finish
   activate_tradition tr_expansion_finish
   activate_tradition tr_prosperity_finish
   activate_ascension_perk ap_technological_ascendancy
   activate_ascension_perk ap_one_vision
   ```
   **Check H:** Mind over Matter is absent. The other paths can be picked.
10. `play <PDA Psi id>`, manual save `pda-a-end`, and tell me. I read `error.log` and
    `game.log` and record the results here.

## Results

**Run A, setup (2026-12-05, 4.6.2 beta, screenshots `2026_12_05_1`–`6`).**
- `sempire apply pda-run-a`: the three designs load. Walker and Warden are forced to spawn, and
  the designer shows them valid.
- The mod is active. Walker's origin shows our replaced warning ("Psionic Ascension must be the
  first Ascension Path. Once its tree is finished, …"), which comes from the generated
  `pda_replace_l_english.yml`. Warden keeps the vanilla "Blocks access to Psionic Ascension", as
  intended.
- Walker's species gets Latent Psionic from the origin by itself.

**Run A, steps 2–3 (2026-12-05, screenshots `screenshot_2026-12-05_15-13-55`, `15-16-15`, `15-17-03`).**
- Check A passes. With two filler perks, all four paths can be picked. The four
  console-finished trees opened four perk slots. They show as 0/5 and hold 4 of the 7 tree slots
  (enough for psionics and cybernetics; adopt no other tree during the run).
- Check B passes. After Mind over Matter, the other three paths are listed but greyed out (only
  with "Show Unavailable"; vanilla hides them). Biomorphosis's tooltip shows one failing line,
  ours: "Requires the tradition tree of the first Ascension Path to be finished."

**Run A, steps 4–5 (2026-12-05, screenshots `15-18-26` to `15-28-36`).**
- Adopting Psionics fired the "Psionic Ascension" event and started the situation of the same
  name. Great Awakening waited for stage II; `effect add_situation_progress = 500` moved it on.
- Psionics reached 5/5 (finishing it added a perk slot), and the species showed **Psionic** on
  hover (3 variants).
- Check C passes. Biomorphosis, Synthetic Evolution and The Flesh is Weak can be picked again.
  The Flesh is Weak's tooltip shows no failing condition.
- Check D passes (`15-29-26`). After The Flesh is Weak, the Ascensions section disappears even
  with "Show Unavailable": Biomorphosis and Synthetic Evolution are hidden (two non-psionic paths
  stay exclusive), and Mind over Matter is already held.
- Step 7, first try: progress was pushed to the end while paused and before any Augmentation
  Center existed. The situation completed, and its one final `cyber.3` found no center and
  converted nobody (save of 2200.04.01: `situation_cyberization_complete` set, no cyber species).
  Vanilla, not the mod (`../../docs/vanilla-behaviour.md`, "Ascension situations"). Replayed from
  `autosave_2200.02.01` in the corrected order.
- **Check E passes** (replay, `15-44-19`, `15-46-57`, the user's hovers):
  - the cyber variant "Psi Mutatis" is **Cybernetic and Psionic**;
  - the three council leaders are **Cyborg and Psionic**, and the recruitable leader shows both;
  - vanilla would have stripped psionics in both places (`create_cyber_species_effect`,
    `cyberize_leaders_effect`, the leader trait opposites).
  - Confirmed in the manual save `2200.08.01.sav` (taken after `cyber.21`, the final event; the
    `pda-a-dual` of the plan): species 45 holds `trait_psionic` and `trait_cybernetic`, and leader
    134217733 holds `leader_trait_cyborg` and `leader_trait_psionic`. The ruler (117440513) is
    `ethic_spiritualist`, still on species 44, and Psionic only. Every spiritualist leader stayed
    and every egalitarian one converted: vanilla's objector limit in `cyberize_leaders_effect`.
- `error.log` for the session: nothing from our files after the trigger fix.

**Run A, step 8 (2026-12-05, PDA Walker = country 2, screenshots `18-05-13` to `18-14-04`).**
- Check F passes. Mind over Matter and Synthetic Evolution are not listed even with "Show
  Unavailable". Biomorphosis and The Flesh is Weak are listed and refused: tree not finished,
  and "three other Ascension Perks" (2 held; the orange hex next to them is the empty slot).
- Adopting Psionics (in the UI, without Mind over Matter) started "Psionic Ascension". At 5/5
  the species was already Psionic, with the situation at 750/1000.
- **Check G found a gap:** The Flesh is Weak's tooltip failed only on the perk count, not on the
  running situation. Vanilla's `has_ascension_situation_ongoing` lists no psionic situation, so
  `pda_second_path_ready` now names `situation_breach_shroud` and
  `situation_breach_shroud_endbringers` itself.
- **Check G passes** with the fix (relaunched, save `pda-a-walker`, screenshots `18-25-30` to
  `18-26-28`): with the situation running, The Flesh is Weak fails on "Requires the ongoing
  ascension to be completed first." and on the perk count; with the situation done, on the perk
  count alone; after `ap_executive_vigor`, Biomorphosis and The Flesh is Weak can both be picked.
  Synthetic Evolution stays absent.

**Run A, step 9 (2026-12-05, PDA Warden = country 1, screenshot `18-33-09`).**
- First try with only `tr_discovery_finish`: no free slot (one slot, two console perks), so
  the list could not open. A plan error, fixed above (three trees).
- **Check H passes:** with "Show Unavailable", Biomorphosis, Synthetic Evolution and The Flesh is
  Weak are listed and can be picked. Mind over Matter is not listed (Mindwardens, as in vanilla).

**Run A, step 10 (2026-12-05):** final save `2200.10.01.sav` (the plan's `pda-a-end`), played as
PDA Psi. `error.log` of the relaunch (18:17) holds only other Workshop mods' descriptor lines,
nothing from our files; `game.log` only `shroud.2800` (Walker's situation ending). **Run A is
complete:** checks A–H pass, after the psionic-situation fix to `pda_second_path_ready`.

**Next runs:** genetic → psionic (3), synthetic (4, 5), hive/machine (6), assimilator (7),
Machine Chosen (8).

**Governments, test A (2026-12-05, PDA Psi from `2200.10.01`, screenshots `19-03-46` to
`19-05-34`; checklist item 12).** Flags set by console: `transcendent_government`, a month,
`cyber_individualist`.
- `pda.2` recorded `pda_first_government_psionic`. With both flags and no choice the empire
  showed "Democratic Concurrency" (`auth_cyber_democratic_individualist`,
  `gov_cyber_democracy_individualist`): vanilla's file order, the Shroud government lost.
- A month later `pda.1` asked ("Two Ascensions, One State"). After "Let the Shroud shape our
  rule." (`pda_government_psionic` set) the government stayed cybernetic: the weighted copies
  in an authority extension did not win. Replaced by removing the losing government's flags
  (`AGENTS.md`, Advanced governments); test A again from `2200.11.01.sav`.


**Governments, test A again (2026-12-05, option B: the losing flags removed; from
`2200.11.01.sav`, screenshots `19-27-32`, `19-28-03`).** A month on, `pda.1` asked with the new
tooltips ("… are lost for good. Both tradition trees keep all their effects."). Its save
(`2200.12.01.sav`) holds both government flags and `pda_government_asked`. After "Let the Shroud
shape our rule." the empire is **Transcendent Democracy**. With both flags vanilla shows the
cybernetic one, so `cyber_individualist` is gone. **Passes.**

**Governments, test B (2026-12-05, from `2200.10.01.sav`, screenshot `19-30-16`):**
`cyber_individualist`, a month, `transcendent_government`, a month. No question (`game.log`
has no `pda.1`). The autosave of 2200.12.01 holds `pda_first_government_other`,
`pda_government_psionic` and `transcendent_government`, no `cyber_individualist`, government
type `gov_shroud_transcendent_democracy`; the screen shows Transcendent Democracy. **Passes.**
Not run: a declined first government (one flag, so `pda.2` has nothing to decide).

**Dual assimilation (2026-12-08, 4.6.2 beta, the user's cyborg + psionic campaign; screenshot
`screenshot_2026-12-08_23-00-27` shows the block before the fix).** Checklist item 7: "it works"
(the user, after building `open-beta` with the change). Which sub-checks were looked at (the
robot pass, the rate, `error.log`) was not reported.
