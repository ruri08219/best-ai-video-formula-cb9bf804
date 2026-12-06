#!/usr/bin/env python3
"""Best AI Video Formula for Animation — make.fun entry.

Writes the chosen formula to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 1000 characters, so the
entry is validated (length and encodability) before anything is written,
and read back after writing to prove the file holds exactly the entry.
"""
import os
import sys

ENTRY = "FORMULA — Milo the Orange Cat and the Rain Lantern. TEMPLATE: 'Pixar-style 3D, 9:16, 24fps, soft warm light, {scene}, Milo (seed 4177), {camera}, motion 0.3'. CHARACTER LOCK: sheet 'orange tabby, green eyes, blue knitted scarf' + seed 4177 + ref Milo_sheet.png in every prompt. SOUND LOCK: one voice 'Milo-warm' (ElevenLabs), rain loop -18dB + lantern hum, piano motif C major 60bpm 8-bar loop, same meow each scene. QUALITY LOCK: 9:16, 24fps, one style token, motion 0.3, ease in/out, max one camera move per scene, no jump cuts. TOOLS: Midjourney stills → Runway Gen-4 → ElevenLabs → CapCut. SCENES: S1 rain walk, lantern unlit, slow dolly. S2 lantern gold, rain turns to sparkles, static cam. S3 umbrella share, friends, wide shot. CARRY: end each scene on scarf + lantern glow; start next scene from the last frame; check scarf + eyes against the sheet after each render; if the seed drifts, re-render, never patch by hand."

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit("entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text)))
    text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        sys.exit("entry must not be only whitespace")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            sys.exit("read-back mismatch: entry.txt does not hold the entry")


if __name__ == "__main__":
    main()
