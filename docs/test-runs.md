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
7. Assimilator with both traditions: assimilated pops keep both traits after two passes.
8. Shroudwalker Apprentice: after the psionic tree, Engineered Evolution and Flesh is Weak are
   offered, Synthetic Evolution is not. Machine Chosen: Synthetic Age offered.
9. Mindwardens: Mind over Matter still absent. Natural Design: nothing.
10. Two non-psionic paths are still exclusive.

## Results

None yet.
