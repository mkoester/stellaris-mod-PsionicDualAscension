# Publishing

Store copy and checklist for **Psionic Dual Ascension**. Both stores are uploaded through the
**Paradox Launcher**. Only `psionic_dual_ascension/` ships.

## Checklist (alpha, 0.1.0)

The alpha goes out to collect feedback (user, 2026-12-05): run A and the government tests passed
on the 4.6.2 beta, the rest of `docs/test-runs.md` is open. The store text says both: "Alpha:
what has been tested" lists what passed, "What I am watching" the open checklist items. When one
is settled, update the text and re-upload the description. Drop "(Alpha)" from the name and the
text once the checklist has passed.

**0.1.0 is built from 4.6.1, the public game (user, 2026-12-05); 0.1.1 from 4.6.2.** Of the 26
overridden files, two differ between 4.6.1 and the 4.6.2 beta: 4.6.2 adds
`armageddon_bombardment_tomb_world_effect` to `00_scripted_effects.txt`, so the 4.6.1 build breaks
Armageddon bombardment on 4.6.2; and it raises a paragon trait's `command_limit_add` (10/15/20 →
50/75/100) in `10_paragon_traits.txt`. Every patch applies to both; the two builds differ in those
44 lines and the version headers only (checked 2026-12-05). So 0.1.1, built from the beta, waits
on branch `open-beta` (worktree `../worktrees/stellaris-mod-PsionicDualAscension@open-beta`,
where it is played meanwhile) and goes up on 4.6.2's release day, rebuilt from the public 4.6.2.

- [x] Run A and the government tests (`docs/test-runs.md`).
- [x] `name="Psionic Dual Ascension (Alpha)"`, `version="0.1.0"`, `supported_version="v4.6.*"`,
      tags, `picture="thumbnail.png"` (512×512, our own art: `assets/thumbnail.svg`).
- [x] Store text with the alpha sections, short text (2026-12-05).
- [x] Thumbnail redrawn (user's idea, 2026-12-05): three species going psychic, a genetic
      super-soldier, a cyborg and a synth, their third eyes beaming into the Shroud.
- [x] Discord: forum `psionic-dual-ascension` under MODS, invite `J2pkDkYnmq` (2026-12-05), in
      `../docs/discord.md`'s table, `README.md` and the store text; About post pinned, in
      `#start-here`, the Workshop link in since the upload.
- [x] Built from 4.6.1 (`snapshot.py export game-v4.6.1`), `tools/check.sh` against it.
- [x] A load in game (2026-12-05, on the 4.6.2 beta): nothing from our files; only the two
      expected lines, the beta's `on_action_events_1.txt` calling the Armageddon effect 4.6.1 lacks.
- [x] Uploaded to the **Steam Workshop** (`3851338550`) and **Paradox Mods** (`170847`),
      2026-12-05, from the launcher; `remote_file_id` written by it.
- [x] Workshop item Public (API `visibility` 0, the store text in place) and Paradox Mods public
      (API OK, `modVersion` 1), 2026-12-05.
- [x] IDs into the table below and `../docs/store-more-from-me.md`.
- [x] The releases repo's `mods.txt` (2026-12-05, Paradox Mods still `-`: set `170847` now that
      its API answers). Open: its stats-board panels (`workspace_homelab`).
- [ ] `../scripts/store_texts.py --all` and re-upload the other mods' descriptions (with the 4.6
      uploads still owed).
- [x] Repo public; workspace `AGENTS.md`: Private → Public (2026-12-05).
- [ ] Announcement: `../docs/announcement.md`, Discord `#announcements`.

## Update 0.1.1 (game 4.6.2)

Upload only once 4.6.2 is public (expected 2026-12-10): on 4.6.1 it would hand players 4.6.2's
paragon command limits.

- [x] Branch `open-beta`: `version="0.1.1"`, built from the installed 4.6.2 beta (2026-12-05;
      differs from 0.1.0 in exactly the 44 known lines). Played meanwhile: `slink` its copy.
- [x] 4.6.2 public (2026-12-09): snapshot `game-v4.6.2` (the beta's files but one localisation
      line); `tools/build.py` and `tools/check.sh` against the public install: "written: 0",
      "stale: 0", so the beta build stands. Then merge `open-beta` into `main`; `slink` the main
      checkout.
- [x] Dual assimilation in it, seen working in game on the beta build (2026-12-08). The user
      chose to wait for 4.6.2 rather than ship a 4.6.1 build of it now.
- [x] Upload to both stores (2026-12-09; APIs: Workshop public, updated 20:39; Paradox Mods `modVersion` 2). Change note: "Built for Stellaris 4.6.2: carries 4.6.2's changes
      to the game files this mod replaces (Armageddon bombardment works again, paragon command
      limits). An empire with both cybernetic and psionic assimilation can assimilate cyborg
      species too, and assimilation gives both traits in one pass."

## Published IDs

| Store | Item ID | URL |
|---|---|---|
| Steam Workshop | `3851338550` | https://steamcommunity.com/sharedfiles/filedetails/?id=3851338550 |
| Paradox Mods | `170847` | https://mods.paradoxplaza.com/mods/170847/Any |
