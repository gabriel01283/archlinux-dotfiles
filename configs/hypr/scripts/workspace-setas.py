#!/usr/bin/env python3

import json
import subprocess
import sys

step = int(sys.argv[1])

monitors = json.loads(
    subprocess.check_output(
        ["hyprctl", "-j", "monitors"],
        text=True
    )
)

monitor = next(
    (m for m in monitors if m.get("focused")),
    None
)

if monitor is None:
    sys.exit(1)

ranges = {
    "eDP-1": (1, 9),
    "HDMI-A-1": (11, 19)
}

if monitor["name"] not in ranges:
    sys.exit(1)

start, end = ranges[monitor["name"]]
current = monitor["activeWorkspace"]["id"]

if start <= current <= end:
    target = start + (
        (current - start + step) % (end - start + 1)
    )
else:
    target = start if step > 0 else end

subprocess.run(
    [
        "hyprctl",
        "dispatch",
        f'hl.dsp.focus({{workspace = "{target}"}})'
    ],
    check=True
)
