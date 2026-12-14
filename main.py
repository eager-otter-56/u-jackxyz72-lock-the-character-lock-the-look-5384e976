#!/usr/bin/env python3
"""Kaelen, Locked - make.fun micro entry writer.

Writes the character-lock production sheet to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output), creating the directory
if it does not exist yet.
"""

import os

ENTRY_TEXT = (
    "CHAR ANCHORS: Kaelen, 2.5D cel-shaded, silver undercut hair, "
    "brass wire glasses, navy high-collar coat, ochre tunic, amber eyes, "
    "1:0.8 shoulder ratio. Base sheet IP-Adapter weight 0.75. Seed 409211. "
    "2. TEMPLATE: [Kaelen], [Action: opening glowing scroll], "
    "[Camera: 85mm medium shot, eye-level], "
    "[Lighting: amber lantern glow, dark obsidian archive], "
    "[Style: Arcane cel-shade], "
    "Neg: [extra limbs, coat color shift, photorealism, line flicker]. "
    "3. CONTINUITY: LoRA weight 0.8. Brass lantern locked in left hand. "
    "4-frame optical flow transition. "
    '4. SOUND: ElevenLabs "Archivist" (pitch -2, speed 0.95). '
    "SyncLabs lip-sync. Audio: paper rustle at 0:02, "
    "subterranean hum -18dB, muted cello. "
    "5. QC & EXPORT: Topaz Artemis 2x upscale, RIFE 30fps interpolation, "
    "Deflicker 12%. Export 1080p ProRes 422 24fps. "
    '6. TROUBLESHOOT: Glasses missing -> weight "wire glasses:1.4". '
    "Voice pitch drift -> re-clamp RMS -14dB. "
    "Color shift -> apply LUT matcher."
)


REQUIRED_ANCHORS = (
    "Kaelen",
    "silver undercut hair",
    "brass wire glasses",
    "navy high-collar coat",
    "Seed 409211",
    "IP-Adapter weight 0.75",
    "LoRA weight 0.8",
    "Brass lantern locked in left hand",
)


def self_check(text):
    """Fail loudly if any character-lock anchor was dropped in an edit."""
    missing = [anchor for anchor in REQUIRED_ANCHORS if anchor not in text]
    if missing:
        raise ValueError(f"entry text is missing anchors: {missing}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry text must be a single trimmed line")


def main():
    self_check(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to {output_path}")


if __name__ == "__main__":
    main()
