# Publishing

Store copy and checklist for **Psionic Dual Ascension**. Both stores are uploaded through the
**Paradox Launcher**. Only `psionic_dual_ascension/` ships.

## Checklist (alpha, 0.1.0)

The alpha goes out to collect feedback (user, 2026-12-05): run A and the government tests passed
on the 4.6.2 beta, the rest of `docs/test-runs.md` is open. The store text says both: "Alpha:
what has been tested" lists what passed, "What I am watching" the open checklist items. When one
is settled, update the text and re-upload the description. Drop "(Alpha)" from the name and the
text once the checklist has passed.

**Build from 4.6.2 once it is public (expected 2026-12-10), not before.** Of the 26 overridden
files, two differ between 4.6.1 and the 4.6.2 beta (2026-12-05): 4.6.2 adds
`armageddon_bombardment_tomb_world_effect` to `00_scripted_effects.txt`, so a build from 4.6.1
breaks Armageddon bombardment for every player on 4.6.2; and it raises a paragon trait's
`command_limit_add` (10/15/20 → 50/75/100) in `10_paragon_traits.txt`, so a build from the beta
hands 4.6.1 players beta balance. Every patch applies to both versions.

- [x] Run A and the government tests (`docs/test-runs.md`).
- [x] `name="Psionic Dual Ascension (Alpha)"`, `version="0.1.0"`, `supported_version="v4.6.*"`,
      tags, `picture="thumbnail.png"` (512×512, our own art: `assets/thumbnail.svg`).
- [x] Store text with the alpha sections, short text (2026-12-05).
- [x] Thumbnail redrawn (user's idea, 2026-12-05): three species going psychic, a genetic
      super-soldier, a cyborg and a synth, their third eyes beaming into the Shroud.
- [x] Discord: forum `psionic-dual-ascension` under MODS, invite `J2pkDkYnmq` (2026-12-05), in
      `../docs/discord.md`'s table, `README.md` and the store text; About post pinned, in
      `#start-here`. After the upload: the Workshop link into the About post (`WORKSHOP-ID`).
- [ ] 4.6.2 public: `../stellaris-upstream/snapshot.py game` (tag `game-v4.6.2`), then
      `snapshot.py export game-v4.6.2 <dir>`, `tools/build.py --game-dir <dir>/steamapps/common/Stellaris`,
      `tools/check.sh` the same, the vanilla diff (`docs/test-runs.md`), a load in game
      (`error.log`: nothing from our files).
- [ ] Launcher closed → `../scripts/clean-mods.sh -n`, then without `-n` →
      `slink stellaris-mod-PsionicDualAscension/psionic_dual_ascension` →
      `../scripts/store_texts.py --all` → upload to the **Steam Workshop** (starts Hidden: set it
      Public), then **Paradox Mods**. Commit `remote_file_id`.
- [ ] IDs into the table below, `../docs/store-more-from-me.md` (a line in the block, a row in
      "Where it goes"), the releases repo's `mods.txt`; then `../scripts/store_texts.py --all`
      and re-upload the other mods' descriptions.
- [ ] Repo public; workspace `AGENTS.md`: Private → Public.
- [ ] Announcement: `../docs/announcement.md`, Discord `#announcements`.

## Published IDs

| Store | Item ID | URL |
|---|---|---|
| Steam Workshop | — | |
| Paradox Mods | — | |
