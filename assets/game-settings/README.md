# Per-game settings that work on PS4

Custom configs go to `/data/rpcs3/custom_configs/config_<TITLE ID>.yml`. Switch files are empty
files in `/data/rpcs3/`.

| Game | Config | Switch files | Result |
|---|---|---|---|
| Tekken 6 (BLUS30359) | config_BLUS30359.yml: Max SPURS Threads 5 (v02.60 fight: 6 vs 4 +3.4% fps, 5 as good as 6 - the SPU jobs pace the frame; at v02.38, RSX-bound, 3 and 6 were slower than 4), Accurate SPU Reservations off, RSX FIFO Fast, Multithreaded RSX, DAZ/FTZ on + PPU Vector NaN Handling off (PPU time -3.5%), SPU Block Size Mega (SPU -8.5%; Giga measured no fps gain, v02.60), SPU XFloat Relaxed (SPU -11% more), Resolution Scale 150 (1920x1080 inside: 38.95 vs 39.37 fps, GPU 19% -> 27% busy, v02.62) | `boot-direct-BLUS30359.txt` | menu scene (Lars, ~580 draws) ~46 fps on a base PS4, RSX thread 97% = the limit (v02.38, 2026-11-26); ZCULL settings: no change |
| Tekken Tag Tournament 2 (BLUS31002) | config_BLUS31002.yml: Max SPURS Threads 4 (5 measured -3.3% at v02.61: PPU-bound), Accurate SPU Reservations off, Write Color Buffers off | `precise-sleep-BLUS31002`, `rsx-idle-sleep.txt` + input lag patch (the old `spu-opt.txt` is built in from v03.12) | 37.7-39.6 fps steady in matches (v01.87), was 32-37 |
| Devil May Cry 4 (BLUS30092) | config_BLUS30092.yml: PPU Vector NaN Handling off, DAZ/FTZ on, SPU Block Size Mega | + real-time speed patch | ~40 fps in heavy combat at full game speed |
| Metal Gear Solid 4 (BLUS30109) | config_BLUS30109.yml: LLVM Precompilation off (the mself archive would compile ~10 h) | | launcher -> MGS4.SELF crashes at first flip (open) |

SPU compiler passes: LLVM's standard O2 function simplification pipeline is on for every game from
v03.13 (loop rotation and cleanup, LICM twice, induction variable simplification, full unroll of small
loops, GVN, InstCombine, AggressiveInstCombine, tail call elimination, reassociation, SCCP, jump
threading, correlated value propagation, DSE, ADCE and more). It replaces the v03.11/v03.12 hand list.
The v03.09 list was measured on TTT2 (SPU load -10-15%); the O2 pipeline has not been measured on the
console yet. An empty
`/data/rpcs3/no-spu-opt-<TITLE ID>.txt` turns the passes off for one game; `no-spu-opt.txt` turns them off
for all games. The old `spu-opt.txt` and `spu-opt-<TITLE ID>.txt` files are no longer needed.

From v02.69 two of the switch files above are built in for every game and no longer read: precise
sleeps (was `precise-sleep-<TITLE ID>`; `precise-sleep-off-<TITLE ID>` now leaves a game out) and the
sleeping RSX wait (was `rsx-idle-sleep.txt`). Both are PS4 Optimizations (`precise-sleep`,
`rsx-wait-sleep`): Devil May Cry 4 +12% on a still scene, Tekken 6 +0.7% in a fight and +1.9% in the
menu, nothing slower.

## LittleBigPlanet profile

`assets/config_database.txt` carries extra settings for every LittleBigPlanet 1, 2 and 3 serial listed in
`scripts/make-config-db.py`: `SPU Block Size: Mega`, `SPU XFloat Accuracy: Relaxed` and `SPU loop
detection: false` in `Core`, and `MSAA: Disabled` in `Video` (the games draw with 2x MSAA otherwise; the
console runs a 1280x720 internal picture on a 1920x1080 screen). From this fork's general
speed-ups (defaults v18), Relaxed is also the global default for every game without an xfloat line of its
own. Empty switch files force a setting for a title: `/data/rpcs3/db-xfloat-approximate-<TITLE ID>.txt`
for Approximate, `/data/rpcs3/db-xfloat-accurate-<TITLE ID>.txt` for Accurate (without the title ID:
every game). They change the database config only; a game with a custom config sets `SPU XFloat Accuracy`
in that file instead.

**`SPU loop detection` must be off for LittleBigPlanet.** On this hardware the setting yields SPU threads
that poll the decrementer (the timer). The port's Dead Space 3 measurement: 21.5 frames/s with it off,
8.76 with it on (docs/hook.md, v02.87). The console's LittleBigPlanet 1 log with it on showed
`jobmanagerCellSpursKernel` and `audioCellSpursKernel` at 60-99% and 5-11 frames/s. A custom config
replaces the database entry, so check `/data/rpcs3/custom_configs/config_<TITLE ID>.yml`: it must not set
`SPU loop detection: true` (the old automatic configs on the console did; their backups are named
`config_<TITLE ID>.yml.bak-*`).

The console's 2026-12-19 runs: v03.08 (plain, loop detection off, Relaxed, 150% scale) reached 20-21
frames/s in the Pod, up from 5-11; v03.09 (plain+lto, `spu-opt` on, 100% scale) held 21-22 frames/s in the
Pod and 30 in menus; v03.10 (plain+lto, MSAA off) loaded its stored SPU programs at startup with no
recompile and showed 29-30 frames/s in menus, 43-45 frames/s in one light scene, and **15.8-18.4 frames/s
(mostly 17-18 in the steady part, with a 9.8 dip while new SPU blocks compiled) in the story level**
(docs/hook.md, v03.10). The story level was limited by SPU work: five
job managers and the audio SPU used about 4 of 7 cores; GPU waits were 3-5%. The console has
`Resolution Scale: 100` (internal 1280x720, backup `config_NPUA80472.yml.bak-20261219-194956`) and
`MSAA: Disabled` (backups `.bak-20261219-204007`). The old empty switch file
`/data/rpcs3/spu-opt-<TITLE ID>.txt` is no longer needed from v03.12: the extra passes are the default
for every game. v03.11 added more LLVM passes to the switch file's pipeline (SCCP, JumpThreading,
correlated value propagation, a second InstCombine, Reassociation, BDCE and a second DSE/CFG round;
docs/hook.md, v03.11); v03.12 made that list the default. v03.13 replaces it with LLVM's O2 function
simplification pipeline. The pass list in key 1 changes for every game while the cache tag stays the
same, so LittleBigPlanet 1 and every other game compile their SPU programs once more at their first
start after v03.13 and reuse them after that. v03.14 keeps the tag and pass list, so it reuses the
v03.13 pack; it reads the pack and the SPU block cache file, and writes the pack, in large sequential
blocks instead of many small disk operations, which makes starts faster on hard disks. On the console its
first start of LittleBigPlanet 1 loaded 3543 programs from the v03.13 pack, compiled 6 new ones and
reported `pack in memory` at 37.1 s (the fresh v03.13 report was at 216.5 s; docs/hook.md v03.14).
The console's older pack and alias are kept as
`spu-obj-mega-ps4-v1.pack.bak-v0310` and `.alias.bak-v0310`; before installing v03.13, the current
pack and alias were also saved as `spu-obj-mega-ps4-v1.pack.bak-v0312` and `.alias.bak-v0312`. The off
switch is read once at the first SPU compile, so restart RPCS3 after adding or removing it. If a game
crashes or stops with `Verification failed`, create an empty `/data/rpcs3/no-spu-opt-<TITLE ID>.txt`
(all games: `no-spu-opt.txt`) and restart RPCS3 to use only the upstream passes; that changes key 1
again, so the game may compile its SPU programs once more. The matching game
patches are in `assets/patches/LittleBigPlanet.yml`.
