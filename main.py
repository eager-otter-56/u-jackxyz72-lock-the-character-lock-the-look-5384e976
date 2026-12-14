"""Kaelen, Locked — reusable AI video formula entry."""

import os
from pathlib import Path

TEXT = (
    'CHAR ANCHORS: Kaelen, 2.5D cel-shaded, silver undercut hair, '
    'brass wire glasses, navy high-collar coat, ochre tunic, amber eyes, '
    '1:0.8 shoulder ratio. Base sheet IP-Adapter weight 0.75. Seed 409211. '
    '2. TEMPLATE: [Kaelen], [Action: opening glowing scroll], '
    '[Camera: 85mm medium shot, eye-level], '
    '[Lighting: amber lantern glow, dark obsidian archive], '
    '[Style: Arcane cel-shade], '
    'Neg: [extra limbs, coat color shift, photorealism, line flicker]. '
    '3. CONTINUITY: LoRA weight 0.8. Brass lantern locked in left hand. '
    '4-frame optical flow transition. '
    '4. SOUND: ElevenLabs "Archivist" (pitch -2, speed 0.95). '
    'SyncLabs lip-sync. Audio: paper rustle at 0:02, '
    'subterranean hum -18dB, muted cello. '
    '5. QC & EXPORT: Topaz Artemis 2x upscale, RIFE 30fps interpolation, '
    'Deflicker 12%. Export 1080p ProRes 422 24fps. '
    '6. TROUBLESHOOT: Glasses missing -> weight "wire glasses:1.4". '
    'Voice pitch drift -> re-clamp RMS -14dB. '
    'Color shift -> apply LUT matcher.'
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
