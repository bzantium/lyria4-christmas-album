# Ledger

| id | kind | sev | claim | action | status |
|---|---|---|---|---|---|
| B1-1 | bug | high | S3 fails on track 6 (line past the end, drifted times); S3 and S5 never checked | re-timed all tracks in 30 s chunks; spot check 29/30 within 0.5 s (old 22/28 with 2 unplayable) | fixed |
| B1-2 | docs | high | S4 safe check doesn't run (no numpy, mixed paths, wrong metric) | `loop_point.py --seam`, command from repo root, scores in journal | fixed |
| B1-3 | bug | medium | desktop lyrics cut with ellipsis | lines wrap; rail moves by the current line's offsetTop | fixed |
| B1-4 | reliability | medium | localStorage unguarded; #test persists lit windows | try/catch store; test mode never saves | fixed |
| B1-5 | reliability | medium | gapless 1-to-2 and lock-screen play unlogged and unchecked | logged K5; frame-based handoff; Web Audio removed | fixed in code, needs phone check |
| B1-6 | reliability | medium | lyric highlight on coarse timeupdate, undocumented -0.15 s lead | highlight per animation frame; lead documented (spot checks show words 0.1 to 0.3 s early) | fixed |
| B1-7 | story | medium | the page never shows an edit | `edits` per track: panel box on desktop, playing row in the list on phones | fixed |
| B1-8 | security | medium | copying demo/ would publish run docs | run docs moved to docs/demo/; copy list and grep in design.md | fixed |
| B1-9 | scope | medium | audio-reactive layer serves no beat and risks iOS lock-screen stalls | removed analyser; CSS glow pulse; constant snow | fixed |
| B1-10 | docs | low | blocker log lacks versions, classes, repros | columns and classes added | fixed |
| B1-11 | security | low | #test hook in public page can fake progress | test mode no longer saves; strip before blog copy | fixed |
| B1-12 | security | low | preview server serves the repo root over the tailnet | tailnet only, no keys found | dropped: local preview only |
| B1-13 | scope | low | duplicate prev/next controls in the scene card | removed the card's buttons | fixed |
| B1-14 | scope | low | fullscreen button left over from v3 | removed button and f key | fixed |
