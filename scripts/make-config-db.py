# Converts RPCS3's config database (the per-game recommended settings the desktop app downloads
# from https://api.rpcs3.net/config/?api=v1 and applies at boot) into assets/config_database.txt,
# which the package carries: one block per game, "@@ <serial>" followed by its YAML settings.
# rpcs3/ps4/ps4_main.cpp reads it for g_emu_callbacks.get_database_config.
#   python3 make-config-db.py [db.json]   (downloads the current database without an argument)
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))

# This fork's LittleBigPlanet speed profile (PS3 versions of LittleBigPlanet 1, 2 and 3). These lines are
# added on top of RPCS3's recommended settings for every serial the patches in assets/patches/
# LittleBigPlanet.yml cover:
# - SPU Block Size Mega: a whole SPU function is compiled as one unit, with its registers kept in host
#   registers across blocks and loops (base PS4, docs/hook.md v02.87: +8 to +15% in Grand Theft Auto IV).
# - SPU XFloat Accuracy Relaxed: no zero/non-finite masks around SPU float code (base PS4, Dead Space 3's
#   SPU-bound audio threads: +28%). If a title misbehaves, an empty /data/rpcs3/db-xfloat-approximate-
#   <TITLE ID>.txt leaves the xfloat line out (Approximate is used); a custom config replaces the entry.
# - SPU loop detection off: on Dead Space 3 the SPU job/audio threads poll the decrementer; yielding them
#   cut its title scene from 21.5 to 8.76 frames/s. The console's old LBP custom configs had it on and
#   dropped to 5-11 frames/s with jobmanagerCellSpurs threads at 60-99%; the LBP entries force it off
#   even when the global config has it on (a custom config still replaces the entry).
# - MSAA Disabled: LittleBigPlanet 1, 2 and 3 draw with 2x MSAA (RPCS3's database says Auto for several
#   serials); disabling it removes the doubled fill work in busy levels, on a 1080p screen with a
#   1280x720 internal picture. Every serial's own MSAA line is replaced so a fresh entry gets it too.
LBP_SERIALS = (
    # LittleBigPlanet 1.30
    "BCES00141 BCES00611 BCUS98148 BCUS98208 BCJS30018 BCAS20058 BCAS20078 NPEA00241 NPUA80472 NPJA00052 "
    # LittleBigPlanet 2 1.33
    "BCES00850 BCES01086 BCES01345 BCES01346 BCES01693 BCES01694 BCUS98245 BCUS98372 "
    "BCAS20113 BCAS20201 BCJS30058 NPEA00324 NPEA00437 NPUA80662 "
    # LittleBigPlanet 3 1.26
    "BCES01663 BCES02068 BCUS81138 BCUS98362 BCAS20322 NPEA00515 NPUA81116 NPHA80277"
).split()

LBP_CORE = (("SPU Block Size", "Mega"), ("SPU XFloat Accuracy", "Relaxed"), ("SPU loop detection", "false"))
LBP_VIDEO = (("MSAA", "Disabled"),)


def set_settings(config, block, settings):
    """Sets key/value lines in a block of a per-game YAML config (creates the block if needed)."""
    header = block.rstrip(":") + ":"
    lines = config.splitlines() if config else []
    if header in lines:
        start = lines.index(header)
        end = start + 1
        while end < len(lines) and (not lines[end].strip() or lines[end].startswith(" ")):
            end += 1
    else:
        lines.append(header)
        start = len(lines) - 1
        end = len(lines)
    found = {}
    for i in range(start + 1, end):
        if lines[i].startswith("  ") and not lines[i].startswith("   "):
            found.setdefault(lines[i].strip().split(":", 1)[0], i)
    for key, value in settings:
        line = "  %s: %s" % (key, value)
        if key in found:
            lines[found[key]] = line
        else:
            lines.insert(end, line)
            end += 1
    return "\n".join(lines)


if len(sys.argv) > 1:
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
else:
    with urllib.request.urlopen("https://api.rpcs3.net/config/?api=v1", timeout=60) as r:
        data = json.load(r)

games = data["games"]

for serial in LBP_SERIALS:
    entry = games.setdefault(serial, {})
    config = entry.get("config", "").replace("\r\n", "\n").strip("\n")
    config = set_settings(config, "Video", LBP_VIDEO)
    entry["config"] = set_settings(config, "Core", LBP_CORE)

out = os.path.join(HERE, "..", "assets", "config_database.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for serial in sorted(games):
        config = games[serial].get("config", "").replace("\r\n", "\n").strip("\n")
        if config:
            f.write("@@ %s\n%s\n" % (serial, config))
print("%d games -> %s" % (len(games), out))
