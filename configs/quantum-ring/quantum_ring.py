#!/usr/bin/env python3
import fcntl
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Gtk4LayerShell", "1.0")
from gi.repository import Gtk, Gdk, GLib, Gtk4LayerShell as LayerShell

SIZE = 56
DURATION = 1.5
CACHE = Path.home() / ".cache"
STATE = CACHE / "quantum-ring-state.json"
LOCK = CACHE / "quantum-ring.lock"
SCRIPT = Path(__file__).resolve()


def volume_info():
    output = subprocess.check_output(
        ["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"],
        text=True
    )
    match = re.search(r"Volume:\s*([0-9.]+)", output)
    if not match:
        raise RuntimeError("Não foi possível ler o volume")
    return round(float(match.group(1)) * 100), "[MUTED]" in output


def focused_monitor():
    try:
        data = json.loads(subprocess.check_output(
            ["hyprctl", "-j", "monitors"], text=True
        ))
        return next(
            (m["name"] for m in data if m.get("focused")), None
        )
    except Exception:
        return None


def send_command(action):
    commands = {
        "raise": ["wpctl", "set-volume", "-l", "1.0",
                  "@DEFAULT_AUDIO_SINK@", "5%+"],
        "lower": ["wpctl", "set-volume",
                  "@DEFAULT_AUDIO_SINK@", "5%-"],
        "mute": ["wpctl", "set-mute",
                 "@DEFAULT_AUDIO_SINK@", "toggle"],
    }
    subprocess.run(commands[action], check=True)
    value, muted = volume_info()

    CACHE.mkdir(parents=True, exist_ok=True)
    temp = STATE.with_name(f"{STATE.name}.{os.getpid()}.tmp")
    temp.write_text(json.dumps({
        "volume": value,
        "muted": muted,
        "monitor": focused_monitor(),
        "updated": time.time()
    }))
    os.replace(temp, STATE)

    env = os.environ.copy()
    env["LD_PRELOAD"] = "/usr/lib/libgtk4-layer-shell.so.0"
    subprocess.Popen(
        [sys.executable, str(SCRIPT), "--display"],
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True
    )


class QuantumRing(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="local.quantum.ring.live")
        self.volume = 0
        self.muted = False
        self.updated = 0
        self.last_state = None
        self.current_monitor = None

    def do_activate(self):
        self.window = Gtk.ApplicationWindow(application=self)
        self.window.set_default_size(SIZE, SIZE)
        self.window.set_decorated(False)

        css = Gtk.CssProvider()
        css.load_from_data(
            b"window { background: transparent; }"
        )
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            css,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        LayerShell.init_for_window(self.window)
        LayerShell.set_layer(
            self.window, LayerShell.Layer.OVERLAY
        )
        LayerShell.set_anchor(
            self.window, LayerShell.Edge.TOP, True
        )
        LayerShell.set_anchor(
            self.window, LayerShell.Edge.RIGHT, True
        )
        LayerShell.set_margin(
            self.window, LayerShell.Edge.TOP, 20
        )
        LayerShell.set_margin(
            self.window, LayerShell.Edge.RIGHT, 20
        )
        LayerShell.set_keyboard_mode(
            self.window, LayerShell.KeyboardMode.NONE
        )

        self.area = Gtk.DrawingArea()
        self.area.set_content_width(SIZE)
        self.area.set_content_height(SIZE)
        self.area.set_draw_func(self.draw)
        self.window.set_child(self.area)

        self.refresh()
        self.window.present()
        GLib.timeout_add(50, self.tick)

    def refresh(self):
        try:
            data = json.loads(STATE.read_text())
            self.volume = data["volume"]
            self.muted = data["muted"]
            self.updated = data["updated"]

            name = data.get("monitor")
            if name and name != self.current_monitor:
                display = Gdk.Display.get_default()
                monitors = display.get_monitors()
                for i in range(monitors.get_n_items()):
                    monitor = monitors.get_item(i)
                    if monitor.get_connector() == name:
                        LayerShell.set_monitor(self.window, monitor)
                        self.current_monitor = name
                        break

            self.area.queue_draw()
        except (OSError, ValueError, KeyError):
            pass

    def tick(self):
        try:
            stat = STATE.stat()
            marker = (stat.st_mtime_ns, stat.st_ino)
            if marker != self.last_state:
                self.last_state = marker
                self.refresh()
        except OSError:
            pass

        if time.time() - self.updated >= DURATION:
            self.quit()
            return False
        return True

    def draw(self, area, cr, width, height):
        cx, cy = width / 2, height / 2

        cr.set_source_rgba(0.045, 0.025, 0.085, 0.90)
        cr.arc(cx, cy, 27, 0, 2 * math.pi)
        cr.fill()

        cr.set_line_width(4)
        cr.set_source_rgb(0.20, 0.12, 0.29)
        cr.arc(cx, cy, 22, 0, 2 * math.pi)
        cr.stroke()

        fraction = min(max(self.volume / 100, 0), 1)

        if not self.muted and fraction > 0:
            cr.set_line_cap(1)
            cr.set_source_rgb(0.70, 0.32, 1.0)
            cr.arc(
                cx, cy, 22, -math.pi / 2,
                -math.pi / 2 + 2 * math.pi * fraction
            )
            cr.stroke()

        text = "×" if self.muted else str(self.volume)
        cr.select_font_face("Sans", 0, 1)
        cr.set_font_size(17 if self.muted else 13)
        ext = cr.text_extents(text)

        cr.set_source_rgb(0.91, 0.80, 1.0)
        cr.move_to(
            cx - ext.width / 2 - ext.x_bearing,
            cy - ext.height / 2 - ext.y_bearing
        )
        cr.show_text(text)


def run_display():
    CACHE.mkdir(parents=True, exist_ok=True)
    with LOCK.open("a+") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return

        app = QuantumRing()
        app.run([str(SCRIPT)])


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in (
        "raise", "lower", "mute"
    ):
        send_command(sys.argv[1])
    elif sys.argv[1:] == ["--display"]:
        run_display()
    else:
        print("Uso: quantum_ring.py raise|lower|mute")
        sys.exit(1)
