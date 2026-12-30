"""Makes a PNG image of a schematic with a tool that is already on the machine, if there is one."""

import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path

BROWSERS = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "microsoft-edge", "msedge", "brave-browser"]
PLACES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
]
PATTERNS = ["~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome", "/opt/pw-browsers/chromium-*/chrome-linux*/chrome",
            "~/Library/Caches/ms-playwright/chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium"]


def find_browser():
    for name in BROWSERS:
        found = shutil.which(name)
        if found:
            return found
    for place in PLACES:
        if os.path.exists(place):
            return place
    for pattern in PATTERNS:
        found = sorted(glob.glob(os.path.expanduser(pattern)))
        if found:
            return found[-1]
    return None


def render(svg, png, width, height, scale=2):
    """Write the image. Returns the name of the tool that made it, or None when the machine has no tool."""
    svg, png = Path(svg).resolve(), Path(png).resolve()
    attempts = []
    browser = find_browser()
    if browser:
        attempts.append(("a browser", [browser, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                                       "--disable-background-networking", "--disable-component-update", "--disable-sync",
                                       "--force-device-scale-factor=%s" % scale, "--window-size=%d,%d" % (width, height),
                                       "--default-background-color=ffffffff", "--screenshot=%s" % png, svg.as_uri()]))
    if shutil.which("rsvg-convert"):
        attempts.append(("rsvg-convert", ["rsvg-convert", "-z", str(scale), "-b", "white", "-o", str(png), str(svg)]))
    if shutil.which("inkscape"):
        attempts.append(("inkscape", ["inkscape", str(svg), "--export-type=png", "--export-filename=%s" % png,
                                      "--export-background=white", "--export-dpi=%d" % (96 * scale)]))
    for name, command in attempts:
        try:
            if png.exists():
                png.unlink()
            subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60, check=False)
        except (OSError, subprocess.SubprocessError):
            continue
        if png.exists() and png.stat().st_size > 0:
            return name
    return None
