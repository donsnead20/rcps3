<p align="center">
  <img src="sce_sys/icon0.png" alt="RPCS3 for PS4" width="256">
</p>

<p align="center">
  <a href="https://github.com/iHaiDeeZ/rcps3/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/iHaiDeeZ/rcps3?label=release&color=9b7bff"></a>
  <img alt="PS4 homebrew" src="https://img.shields.io/badge/PS4-homebrew-1f5fd6">
  <img alt="PS3" src="https://img.shields.io/badge/PS3-RPCS3-48e0ff">
  <a href="LICENSE"><img alt="GPL-2.0" src="https://img.shields.io/badge/license-GPL--2.0-ff8ad4"></a>
</p>

<h3 align="center">Your PS3 library, on the PS4.</h3>

<p align="center">
  <a href="https://github.com/iHaiDeeZ/rcps3/releases/latest"><b>⬇ Get the latest version</b></a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#controls">Controls</a> ·
  <a href="#game-compatibility">Compatibility</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#building">Building</a>
</p>

---

## AI NOTICE
This is basically a personal project. Yes this fork is gonna be vibecoded and i dont really care about your opinions because this is a personal project

## Overview

This is the [RPCS3](https://rpcs3.net) PlayStation 3 emulator as an app for jailbroken PS4 consoles,
launched from the home screen like any other. Your games show up in RPCS3's own **Big Picture mode**,
you pick one and play with a DualShock 4 standing in for the DualShock 3. Pressing **L3 + R3** during
a game opens RPCS3's home menu, with its settings and the way back to the game list.

Under the hood, RPCS3's LLVM recompilers turn the PS3's PowerPC (PPU) and SPU code into x86-64 code
for the PS4's CPU, and rendering goes through RPCS3's Vulkan renderer on Mesa's RADV driver, adapted
to submit work directly to the PS4's AMD GPU.

The PS3 is a demanding machine to emulate and the PS4's CPU is modest: many games run, few run at
full speed. See the [compatibility table](#game-compatibility) for what has been tested.

You bring your own game backups and the PS3 firmware. Nothing copyrighted is bundled: no games,
firmware or keys.

## Highlights

**RPCS3, as it is on a PC**
- RPCS3's own interface: Big Picture mode lists your games, the home menu has the settings.
- Disc games as folders or `.iso` images, PSN games, updates and DLC from `.pkg` files.
- RPCS3's game database is built in: about 2,200 games start with the settings RPCS3 recommends for
  them, with no setup.
- RPCS3 game patches (patch format 1.2) work, as on a PC.

**Built for the PS4's hardware**
- Profile-guided, link-time optimised build of the whole emulator.
- PS4-specific speed-ups to the PPU and SPU recompilers and the graphics path, each one a switch
  (**Home menu → Settings → Advanced → PS4 Optimizations**), so a game that misbehaves can be run
  with RPCS3's own code paths.
- Compiled PPU and SPU code and shaders are kept: the first start of a game is slow, the next ones
  are much quicker.
- On a PS4 Pro, the model, Boost Mode and the measured CPU clock are shown, with a tip when Boost Mode
  is off.

**One controller per player**
- Every signed-in user gets a DualShock 4 as a DualShock 3, in the order they picked them up.

**Ready for bug reports**
- A start log, crash and freeze reports, and the console's own error history, all on the console
  for you to send in.

## Getting started

**You need:** a jailbroken PS4 or PS4 Pro with **GoldHEN**, an FTP connection to it, the **PS3
firmware** (`PS3UPDAT.PUP` from Sony's PS3 update page), and dumps of games you own.

1. Grab the latest **`rpcs3-vXX.YY.pkg`** from the [releases page](https://github.com/iHaiDeeZ/rcps3/releases/latest)
   and install it with GoldHEN's **Package Installer**.
2. Start **RPCS3** once: it creates **`/data/rpcs3/`**.
3. Put **`PS3UPDAT.PUP`** in `/data/rpcs3/` and start the app again: the firmware is installed over
   Big Picture mode and the file is renamed `PS3UPDAT.PUP.installed`.
4. Put your disc games in **`/data/rpcs3/games/`**: folders with `PS3_GAME` inside, or `.iso` images.
5. PSN games, updates and DLC: put the `.pkg` files in **`/data/rpcs3/packages/`** and install them
   from Big Picture mode's **Packages** page. Their licences (`.rap`) go in
   `/data/rpcs3/dev_hdd0/home/00000001/exdata/`.

> **Tip:** a game's first start compiles all its code. That can take from a few minutes to 20 minutes
> or more for a large game, with the loading screen up. Let it finish: it happens once.

**Updating:** install the newer package on top of the old one. Everything you've set up lives in
`/data/rpcs3/` and survives updates. After an update that changes the recompilers or the graphics
driver, each game compiles once more on its next start.

## Controls

The DualShock 4 is a DualShock 3: same buttons, same places.

| DualShock 4 | PS3 |
|---|---|
| Cross / Circle / Square / Triangle | Cross / Circle / Square / Triangle |
| L1 / R1, L2 / R2 | L1 / R1, L2 / R2 |
| Left / right stick, L3 / R3 | Left / right stick, L3 / R3 |
| D-pad | D-pad |
| OPTIONS | START |
| Touchpad click | SELECT |
| **L3 + R3** | **PS button** (RPCS3's home menu) |

The PS4's own PS button stays with the PS4. Buttons can be changed in the home menu's pad settings.

## Settings at a glance

Everything is in RPCS3's home menu (**L3 + R3**), as on a PC: CPU, GPU, audio, input, system and
advanced settings, globally or per game.

- **Recommended settings:** RPCS3's game database is applied for you. A game you give its own
  settings (a custom configuration) no longer gets the database's settings, so only change what you
  need to.
- **PS4 Optimizations** (Settings → Advanced): the port's own speed-ups, all on by default. Turn them
  off to compare with RPCS3's own code when a game misbehaves.
- **Game patches:** RPCS3 patch files go in `/data/rpcs3/patches/<title ID>_patch.yml`, switched on
  in `/data/rpcs3/patch_config.yml`. The patches and per-game settings we've tested are in
  [`assets/patches`](assets/patches) and [`assets/game-settings`](assets/game-settings).

## Speed-ups for every game (this fork)

This fork adds general speed-ups, and a speed profile for the PS3 versions of LittleBigPlanet 1, 2 and 3:

- **SPU Block Size Mega** is the default for every game (PS4 defaults v17). It compiles a whole SPU
  function as one unit. Measured on a base PS4: +8 to +15% in Grand Theft Auto IV's game scene.
- **SPU XFloat Accuracy Relaxed** is the default for every game without a setting of its own (PS4
  defaults v18). It uses the float hardware's rounding on the last SPU float instructions instead of the
  wider approximation. The port's console measurements: Dead Space 3's title scene 21.5 -> 27.5 frames/s
  (+28%), Tekken 6 SPU time -11%. The database entries for LittleBigPlanet 1, 2 and 3 ask for Relaxed as
  well. A game's database entry or custom config still overrides it. To force Approximate for a title,
  create an empty file `/data/rpcs3/db-xfloat-approximate-<TITLE ID>.txt`; to force Accurate, create
  `/data/rpcs3/db-xfloat-accurate-<TITLE ID>.txt`. Without the title ID they apply to every game. These
  files change the database config; a game with a custom config sets `SPU XFloat Accuracy` in its own
  file instead.
- **Full LLVM O2 SPU compiler pipeline** (PS4 defaults v03.13). The SPU compiler runs LLVM's standard
  O2 function simplification pipeline on each SPU program: loop rotation and cleanup, LICM twice,
  induction variable simplification, full unroll of small loops, GVN, InstCombine, AggressiveInstCombine,
  tail call elimination, reassociation, SCCP, jump threading, correlated value propagation, DSE, ADCE and
  more. This replaces the shorter hand-written list of v03.11/v03.12. The v03.09 pass list cut Tekken Tag
  Tournament 2's SPU load by 10-15%; the O2 pipeline has not yet been measured on the console. A game
  that crashes or stops with `Verification failed` can turn the passes off with an empty
  `/data/rpcs3/no-spu-opt-<TITLE ID>.txt` (all games: `/data/rpcs3/no-spu-opt.txt`); restart RPCS3 after
  adding or removing it. The old `spu-opt*.txt` files are no longer needed. The cache tag stays
  `03.09 Dec 19 2026 18:39:54`; the pass list in key 1 changed for every game, so each game compiles its
  SPU code once more at its first start after v03.13 (and may take longer than before, since the O2
  pipeline also runs loop passes and unrolls small loops) and reuses it later. With an off file the key
  goes back to the upstream baseline passes, so that game compiles again once if its baseline records
  are not in the pack.
- **SPU loop detection is off for LittleBigPlanet 1, 2 and 3**, and off by default. It yields SPU
  threads that poll the timer: Dead Space 3's title scene was 8.76 frames/s with it on against 21.5 with
  it off (docs/hook.md v02.87). On the console, LittleBigPlanet 1 went from 5-11 frames/s to 21-22
  frames/s with the setting off (v03.09, 100% resolution). A custom config replaces the
  database entry, so make sure `/data/rpcs3/custom_configs/config_<TITLE ID>.yml` does not set `SPU loop
  detection: true`. The LittleBigPlanet profile also turns **MSAA off** (`Video: MSAA: Disabled`), since
  the games otherwise draw with 2x MSAA. On the console, the LittleBigPlanet 1 custom config also sets
  `Resolution Scale: 100`; the extra SPU passes are now on for every game (v03.12, and from v03.13 as
  LLVM's O2 pipeline), so the old `spu-opt-NPUA80472.txt` switch file is no longer needed. The v03.10 console trace showed the story
  level at 15.8-18.4 frames/s
  (mostly 17-18 in the steady part, with a dip to 9.8 while new SPU blocks compiled), limited by SPU work:
  five job managers and the audio SPU took about 4 of 7 cores, and GPU
  waits were only 3-5%. v03.11 added more LLVM passes to the SPU optimizer (SCCP, JumpThreading,
  correlated value propagation, a second InstCombine, Reassociation, BDCE and a second DSE/CFG round);
  v03.12 makes this longer pipeline the default for every game, with `no-spu-opt.txt` or
  `no-spu-opt-<TITLE ID>.txt` to turn it off; v03.13 replaces that list with LLVM's full O2 function
  pipeline, so every game (LittleBigPlanet 1 included) compiles its SPU code once more at its first start
  after v03.13. The cache tag stays `03.09 Dec 19 2026 18:39:54`. The
  older packs and aliases on the console are kept as `.bak-v0310` and `.bak-v0312`. Neither the off switch nor the custom
  settings are in the packaged database; see docs/hook.md for the measurements.
- **Stored SPU code survives updates** (v03.10): the key for stored SPU programs no longer holds the
  package version and build time, so installing a new version reuses the existing SPU pack and does not
  compile the game's SPU code again. Runtime SPU compile workers also run at the lowest priority, so a
  level's new code compiles on free cores without taking time from the emulation and graphics threads.
  v03.10's trace confirmed the reuse (3,419 programs loaded, no passes) and workers at 33-40%. Change the
  tag in `SPULLVMRecompiler.cpp` only when the SPU translation or LLVM changes; a pass change belongs in
  key 1's pass list (v03.11 added passes there and kept the tag, so only opt-enabled games like
  LittleBigPlanet get new keys).
- **SPU code pack for hard disks** (v03.14): the stored SPU program pack (up to 64 MiB) is read once
  into memory in one sequential read when it opens, and its headers are parsed there. Objects read from
  memory instead of thousands of separate disk reads at different positions. New objects are collected
  in memory and written in 512 KiB sequential blocks (the key 1 -> key 2 list in 64 KiB blocks), and a
  rewrite of the pack writes 1 MiB blocks. This removes the many small seeks and writes that are slow on
  a hard disk. Pending records and alias pairs are also written when a game stops. The game's SPU block
  cache file (`spu-<block size>-v1-tane.dat`) is read in 1 MiB sequential blocks and parsed while it is
  read, instead of many small positioned reads. The cache tag and key 1 pass list do not change, so
  v03.14 reuses the packs made by v03.13 (LittleBigPlanet 1 loads its stored programs without
  recompiling them; its first v03.14 start compiled 6 new ones). The
  `SPU objects:` trace line ends with `pack in memory` or `pack on disk`. On the console, the first
  v03.14 start of LittleBigPlanet 1 loaded 3543 programs from the v03.13 pack, compiled 6 new ones,
  and printed the `SPU objects:` report at 37.1 s instead of 216.5 s for the fresh v03.13 build
  (docs/hook.md v03.14).
- **SPU wake waits** (`spu-wake-seq`) are on by default. A thread that wrote a signal to wake an SPU
  thread waits microseconds instead of up to 500 us (docs/hook.md v02.94: Sonic the Hedgehog's main
  thread 93-94% -> 65% busy, its waits 212 -> 11 us). Create an empty file
  `/data/rpcs3/no-spu-wake-seq.txt` to turn it off.
- **Shorter starts:** cached PPU code unpacks straight into its final image instead of through a
  temporary vector and a copy, and is kept as zstd (old gzip caches are converted on their first load);
  SPU programs and shader records reuse one zstd context and buffer per thread; shader records load
  under a shared lock; and file reads that need a staging buffer reuse one 64 KiB buffer per thread.
- **Faster `vsh.self` start:** `vsh.self` no longer precompiles every module in `/dev_flash` before it
  starts; a module compiles when it is loaded, and cached parts still load at once. v03.18: `vsh.self`
  and its modules use the normal (optimized) PPU code generator again by default, and the console shows
  the gain: in the `Air Paint` theme the XMB holds 60 frames/s (its frame limit) with the main PPU
  thread at 20% busy instead of 31-34%; the default 3D theme stays SPU-bound. Their objects have a new
  cache name (`v8-kup27`), so after v03.18 the XMB compiles its loaded modules once more when they load
  (on the console: 200 parts in about 18 minutes of XMB use, with 7 freezes of 10 s or more, up to
  35 s of 0 frames/s; the parts stay cached for the next starts); the fast-codegen objects of
  v03.15-v03.17 stay on disk. Create an empty
  `/data/rpcs3/ppu-fast-codegen-vsh.txt` to go back to LLVM's fast code generator for `vsh.self`
  (compiles much faster, runs slower; the v03.15-v03.17 cache loads at once). For games,
  `/data/rpcs3/ppu-fast-codegen.txt` or `/data/rpcs3/ppu-fast-codegen-<TITLE ID>.txt` turns the faster
  compile on; existing cached objects keep loading.
- **No frame drop from the compile hints (v03.19):** the progress dialog refreshed the message overlay
  every 10 ms, and each refresh asked for a native UI flip (a hard sync and a second flip of the
  frame). With a compile hint on screen during module loads, the console's XMB stayed at 37-38 frames/s
  with 38 hard syncs a second (60 frames/s and 0 hard syncs without the hint). The hint now animates
  only while no frame was presented for 100 ms (a compile froze the picture); frames at 10 frames/s or
  more keep their flips. No cache change: v03.19 compiles nothing again.
- **Shorter PPU compile freezes when `vsh.self` loads modules (v03.20):** a module that `vsh.self` loads
  while it runs uses its optimized code when it is in the cache; if not, it uses the fast code (a cache
  load, or a compile expected about 3.6 times shorter than the optimized one), and the optimized part is compiled
  in the background by one low priority thread for the next load. The `vsh.self` boot compile and games
  keep the optimized code generator. Cache names are unchanged (`v8-kup27` optimized, `v8-kup07` fast),
  so the optimized parts already in the cache load as before and fast objects of v03.15-v03.17 load
  again for such modules. Create an empty `/data/rpcs3/no-ppu-fast-first.txt` to turn it off.
- **Faster vsh loads and calmer wait loops (v03.21):** the `vsh.self` boot compile and modules with far
  jumps now also use fast-first (fast code now, optimized code compiled in the background by two low
  priority workers while XMB runs; the background queue is dropped when a title starts). Many wait loops
  (VM locks, thread suspend, RSX pause/offloader/present, Vulkan fence/event/query waits, overlays) now
  spin briefly, yield, and after about 1 ms sleep 50 us instead of burning a core (from the
  `progress_backoff` idea in `RoberixStudios/rpcs3-port-for-ps4`). Cache names are unchanged. Create
  `/data/rpcs3/no-ppu-fast-first-boot.txt` to turn off fast-first for the boot compile and
  `/data/rpcs3/no-ps4-backoff.txt` to turn off the wait backoff.
- **Start games from the PS3 XMB and a clean Game column (v03.22):** pressing Cross on a game in the XMB
  starts it in its own process (the game keeps its own settings). The XMB
  no longer lists RPCS3's test folder (`TEST12345`) or Game Data folders such as LittleBigPlanet's
  `BCUS98148_USER1` as Corrupted Data; the old XMB metadata database is backed up once to
  `/data/rpcs3/mms_db_backup_v0322` and built again on the first v03.22 XMB start. PSN games need no
  `.rif`/`act.dat` activation for the XMB start: VSH sees the game's EBOOT license type as Free DRM in
  its read buffer only, so the file on disk is not changed. The v03.22 console test showed the clean Game
  column, but the game start stopped with `80029530` (NPDRM format error): VSH also checks the NPD header
  hash, which the license change broke. v03.23 rebuilds that hash in the read buffer too, with the same
  key (`klic_ps3_free`). The v03.23 console test passed the DRM and format checks, then VSH freed its
  graphics context to start the game and the emulator froze on an RSX thread access violation (black
  screen). v03.24 fixes that teardown (the RSX thread now waits for a new context instead of using the
  freed FIFO control memory) and handles the exitspawn that `vsh.self` can use to start a game: an HDD
  game EBOOT now restarts the app with the game folder in `launch.txt`. The v03.24 console test worked:
  VSH used `sys_process_spawns_a_self2`, the RSX teardown passed, and the game ran with its own settings.
  Big Picture showed for about 20 frames before the game, so v03.25 puts `direct` (and an `xmb` marker) in
  `launch.txt` for the XMB start (both the `sys_process_spawns_a_self2` path and the exitspawn path): the restarted app boots
  the game directly, without Big Picture first. Not yet tried on the console.
- **Network and RPCN settings in the home menu (v03.26):** the in-game Home Menu (L3 + R3) -> Settings
  has a new **Network** tab (seventh tab, friends icon). `Internet enabled` and `PSN status`
  (`Disconnected`, `Simulated`, `RPCN`) are saved with Square into the running game's custom config
  (`/data/rpcs3/custom_configs/config_<TITLE>.yml`) and take effect at the next start of that title;
  they are not written to global `config.yml`. `RPCN server`, `RPCN username`, `RPCN password` and
  `RPCN token` open the on-screen keyboard (Cross) and save to `/data/rpcs3/rpcn.yml` at once; the
  password and token show as `********`. For RPCN, set `Internet enabled` to `Connected`, `PSN status`
  to `RPCN`, enter your RPCN account, save and restart the title; RPCN logs in when a game starts. The
  Home Menu only opens while a game runs, and the tab does not create an RPCN account. Not yet tried on
  the console.
- **XMB network detection and Internet Connection Test (v03.27):** the guest PS3 VSH/XMB now sees a
  connected network. `np_handler` derives a stable Ethernet address from the PSID and reports the guest
  IPv4 address and netmask (`255.255.255.0`), and `sys_net` accepts the `SYS_NET_SOCK_NETCTL` socket used
  by VSH and answers the `AF_ROUTE` route, `ioctl` and `sysctl` queries from `SceNetCtl`. The DHCP
  client's UDP port 68 socket is bound to a loopback port and gets synthetic DHCP OFFER/ACK replies from
  the configured guest address, so XMB Settings -> Network Settings -> Internet Connection Test shows
  `Obtain IP Address: Succeeded` and `Internet Connection: Succeeded`. Tested on the console with the
  v0352 test build of this source; the v03.27 package is uploaded to `/data/pkg` (install it with
  GoldHEN's Package Installer). The toolchain now keeps the `crt1.S` SDK version `0x04508101` when
  `create-fself` makes `eboot.bin` (the v1.3 default `1.00` made PS4 libkernel refuse the 108th thread
  during `vsh` boot).
- **Shuffle masks passed in registers (v03.28):** a program's SHUFB masks are also compiled in when it
  takes the mask in a register ($80-$127) that it does not write before the SHUFB - the caller's masks,
  as LittleBigPlanet's job code does. The first run records them in `ps4-spu-spec3.dat` in the game's
  cache folder, the entry checks the registers, and when a caller passes a different mask that call
  runs a build of the program without masks (the program is not marked rejected in the spec file, since
  callers can pass different masks). `/data/rpcs3/spu-spec-off.txt` turns the shuffle-mask speculation
  off. Cache names and the SPU key 1 tag are unchanged; the constants are part of a program's IR, so a
  program with register masks gets a new key 1 and compiles once more at its first start after v03.28.
  On the console (test build v0335) LittleBigPlanet 1's First Steps held 17.8 frames/s, with 3,589
  programs loaded from the pack before the IR passes and four programs using the no-mask build.
- [`assets/patches/LittleBigPlanet.yml`](assets/patches/LittleBigPlanet.yml) holds community patches that
  turn off MLAA (on the PPU and the SPU), score bubble effects and blur. Copy it to
  `/data/rpcs3/patches/patch.yml` (merge it if that file already exists) and copy
  [`assets/patches/patch_config.yml`](assets/patches/patch_config.yml) to `/data/rpcs3/patch_config.yml`.
  Turn a patch off by setting its `Enabled` line to `false`.

The v03.10 defaults and SPU workers were measured on a PS4 with LittleBigPlanet 1 (docs/hook.md). The
v03.13 SPU pass list (part of key 1) changed for every game, so LittleBigPlanet 1 and all other games
compile their SPU code once more at their first start after v03.13 and reuse it later (the console's
older packs are kept as `spu-obj-mega-ps4-v1.pack.bak-v0310` and `.bak-v0312`). v03.14 keeps the tag and
key 1 pass list, so it loads the v03.13 pack without recompiling the stored programs (its first
v03.14 start compiled 6 new ones); its pack changes only the disk access (console start report:
37.1 s against 216.5 s for the fresh v03.13 build, docs/hook.md v03.14). Add
`no-spu-opt-<TITLE ID>.txt` to use only the upstream passes if the O2 pipeline causes a problem; that
changes key 1 again and may compile the game's SPU code once more. A game
whose xfloat setting changes compiles its SPU code once more and converts its old gzip PPU caches to zstd
on the first load, so its first start takes longer; games whose database or custom config already sets
Relaxed, Approximate or Accurate keep their SPU cache.

## Your files

Everything the app creates sits in **`/data/rpcs3/`**:

- `games/`: your disc games (folders or `.iso`)
- `packages/`: `.pkg` files to install (PSN games, updates, DLC)
- `dev_hdd0/`, `dev_flash/`: the PS3's internal storage and firmware: installed games, saves, licences
- `custom_configs/`: per-game settings (`config_<title ID>.yml`)
- `patches/`, `patch_config.yml`: game patches
- `cache/`: compiled PPU and SPU code, shaders, the driver's pipeline caches
- `config.yml`: your settings
- `launch.txt`: optional, a game's path on the first line to start it directly instead of Big Picture
  mode
- `boot-trace.log`, `cache/RPCS3.log`, `crash.log`, `hang.log`: logs and crash / freeze reports for bug
  reports (the `-prev` ones are from the start before)

## Game compatibility

| Status | Meaning |
|---|---|
| ![Playable](https://img.shields.io/badge/Playable-1ebc61?style=flat-square) | Runs well enough to play through |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Gets into the game, but slowdowns, glitches or freezes get in the way |
| ![Intro](https://img.shields.io/badge/Intro-e08a1e?style=flat-square) | Shows the intro or menus, but doesn't get into the game |
| ![Loadable](https://img.shields.io/badge/Loadable-e74c3c?style=flat-square) | Starts, but stays on a black screen |
| ![Nothing](https://img.shields.io/badge/Nothing-455556?style=flat-square) | Doesn't start, or closes right away |

**Tested by us** on a launch-model PS4 unless noted, frames per second while playing:

| Status | Game | FPS |
|---|---|---|
| ![Playable](https://img.shields.io/badge/Playable-1ebc61?style=flat-square) | God of War: Ghost of Sparta (NPUA80636) | 60 in play, 10 minutes without a drop below 55 after the first minute (v03.06). Some cutscenes stutter. |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Devil May Cry 4 (BLUS30092) | ~40 in heavy combat, at full game speed with the bundled speed patch |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Tekken Tag Tournament 2 (BLUS31002) | 38–40 in matches (its normal rate is 60), with the bundled input lag patch |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Tekken 6 (BLUS30359) | Fights in the 30s, menus ~45 (its normal rate is 60) |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Dead Space 3 | 17–19 |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Alice: Madness Returns (BLUS30607) | 13–18 (its normal rate is 30). The first start compiles for about 20 minutes. |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | Grand Theft Auto IV (BLUS30127) | ~8.5 at the first mission (PS4 Pro) |
| ![Ingame](https://img.shields.io/badge/Ingame-f9b32f?style=flat-square) | LittleBigPlanet (NPUA80472) | 17–18 in the story level, ~30 in menus (PS4 Pro, Boost Mode on). The first start compiles its SPU code. |

A range means the frame rate depends on what's on screen. Tested a game that isn't listed?
[Open an issue](https://github.com/iHaiDeeZ/rcps3/issues) with the game, its title ID, your console
and firmware, and how it ran.

## FAQ

**Why is the first start of a game so long?**
RPCS3 compiles all of the game's PPU code before it starts, and SPU code and shaders as they come.
It keeps what it compiled, so the next starts take seconds to a minute.

**Why are most games slower than on a PS3?**
The PS4's CPU is the bottleneck: the PS3's Cell has a PowerPC core and six SPUs, and translating
them takes far more work than running them. On a PS4 Pro, turn on **Boost Mode** in the PS4's
settings (Settings → System); it makes a real difference.

**A game says it needs the firmware.**
Put `PS3UPDAT.PUP` in `/data/rpcs3/` and restart the app.

**A game renders wrong or crashes, and it works in RPCS3 on a PC.**
Try it with **Settings → Advanced → PS4 Optimizations** off. Either way, report it.

**How do I report a bug?**
[Open an issue](https://github.com/iHaiDeeZ/rcps3/issues). Attach `boot-trace.log`,
`cache/RPCS3.log` and, if there is one, `crash.log` or `hang.log` from `/data/rpcs3/`, and mention
the game, its title ID, the app's version (shown in Big Picture mode, top right), your PS4 model and
firmware.

## Good to know

- Save states aren't supported; save in the game. Your saves are in
  `/data/rpcs3/dev_hdd0/home/00000001/savedata` and carry over to new versions.
- The app's title ID is `RPCS00001`.
- Both the original PS4 and the PS4 Pro have been tested. The Pro is faster with Boost Mode on.

## Building

Built in WSL Ubuntu with the Crema / DolphinPS4 PS4 toolchain (clang 21 + libc++ 21 on OpenOrbis).
The port is a patch on upstream RPCS3 (`patches/rpcs3-ps4.patch`, against the commit in
`patches/BASE.txt`):

```
scripts/seed-build-tree.sh        # ~/rpcs3-build from Crema's build tree (sysroot, Mesa source, host tools)
scripts/clone-rpcs3.sh            # upstream RPCS3 at patches/BASE.txt into ~/rpcs3-build/src/rpcs3
git -C ~/rpcs3-build/src/rpcs3 checkout -b ps4 && git -C ~/rpcs3-build/src/rpcs3 apply patches/rpcs3-ps4.patch
toolchain/rpcs3-overlay.sh        # libc overlay additions (PS4 ucontext layout, savefpu, elf.h, getpagesizes)
scripts/build-deps.sh ffmpeg      # FFmpeg for cellVdec/cellAdec/ATRAC
scripts/build-llvm.sh             # LLVM 21.1.8 libraries (X86) for the recompilers
scripts/sync-mesa-kit.sh          # the Mesa source at ps4-kit's level (its 34 PS4 patches) + patches/mesa
scripts/build-mesa.sh setup       # RADV on GNM
scripts/rebuild-rpcs3.sh          # configure + build (logs in ~/rpcs3-build/logs)
RPCS3_VERSION=01.00 scripts/package-rpcs3.sh [upload]
```

Run the scripts from WSL through `~/rpcs3` (the space in "PS4 Projects" breaks linker flags).
`scripts/save-patch.sh "message"` commits the RPCS3 tree and exports `patches/rpcs3-ps4.patch`.
The build that ships is profile-guided with ThinLTO ([docs/pgo.md](docs/pgo.md)); `rebuild-rpcs3.sh`
configures a new build folder that way once a profile exists, and `package-rpcs3.sh` says which build
it packages. Where WSL does not reach the console, `python tools/push_pkg.py <console ip>
out/rpcs3-vXX.YY.pkg` (on Windows) uploads into `/data/pkg`, reads it back and compares, and removes
the package it supersedes.

**How it fits together:**
- Graphics: RPCS3's Vulkan renderer on RADV/GNM from [ps4-kit](https://github.com/iHaiDeeZ/ps4-kit),
  presented through VideoOut (`rpcs3/ps4/ps4_vulkan.cpp`)
- CPU: RPCS3's PPU and SPU LLVM recompilers (LLVM 21 cross-built for the PS4), JIT code in the
  system's flexible memory
- Memory: the PS3's memory on PS4 direct memory with aliasing (`rpcs3/util/vm_native_ps4.cpp`)
- Input: ScePad as RPCS3's DualShock 4 handler, one per signed-in user
- Audio: sceAudioOut, 48 kHz

The developer's notes are in [docs/hook.md](docs/hook.md) (the TCP 9520 command port for measuring
a running game, and every measurement made with it), [docs/pgo.md](docs/pgo.md) and
[docs/ppc-ideas.md](docs/ppc-ideas.md).

## Thanks

- **[RPCS3](https://rpcs3.net)**: the emulator itself, and everyone who has worked on it
- **[Mesa](https://mesa3d.org)**: the RADV Vulkan driver that draws every frame
- **[LLVM](https://llvm.org)**: the recompilers' code generator
- **[FFmpeg](https://ffmpeg.org)**: video and audio decoding
- **[OpenOrbis](https://github.com/OpenOrbis)**: the PS4 toolchain
- **[Crema](https://github.com/iHaiDeeZ/Crema)** and **[Dolphin for PS4](https://github.com/iHaiDeeZ/DolphinPS4)**:
  the build tree and the RADV-on-GNM work this port started from

## License and disclaimer

Released under the **GNU General Public License v2.0**, the same licence as RPCS3. See [LICENSE](LICENSE).

This is a fan-made project with no ties to Sony Interactive Entertainment or the RPCS3 project.
PlayStation, PS3 and PS4 are trademarks of Sony Interactive Entertainment. Please only play games you
own. This project won't help you find or share game files or firmware.
