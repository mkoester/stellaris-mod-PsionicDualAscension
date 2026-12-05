# Publishing

Store copy and checklist for **Psionic Dual Ascension**. Both stores are uploaded through the
**Paradox Launcher**. Only `psionic_dual_ascension/` ships.

## Checklist (0.1.0)

- [ ] In-game checklist passes (`docs/test-runs.md`).
- [ ] Rebuild from the **public** game: `tools/build.py --game-dir <snapshot export of
      game-v4.6.2>` (never ship files built from a beta), then `tools/check.sh`.
- [ ] Thumbnail: `rsvg-convert -w 512 -h 512 assets/thumbnail.svg -o psionic_dual_ascension/thumbnail.png`.
- [ ] Store text `store/psionic_dual_ascension.bbcode`; Discord forum (skill `discord-new-forum`).
- [ ] Launcher closed → `slink`, `scripts/store_texts.py --all`, `scripts/clean-mods.sh` → upload
      (Workshop, then Paradox Mods); set Public; commit `remote_file_id`.
- [ ] Repo public, `docs/store-more-from-me.md`, workspace `AGENTS.md` Private → Public.

## Published IDs

| Store | Item ID | URL |
|---|---|---|
| Steam Workshop | — | |
| Paradox Mods | — | |
