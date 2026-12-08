import os
from pathlib import Path


ENTRY = '''MILO FORMULA: scene-locked animation, 6x8s, 24fps, 16:9, seed 4291
CHARACTER LOCK (every scene, verbatim): "Milo, small orange tabby, cream belly, green eyes, blue scarf, lantern bell; frame 0."
SOUND LOCK: rain -18dB loop + lantern hum 220Hz -30dB every scene; piano 72BPM; meow only S4.
TEMPLATE: [LOCK] + [action] + [camera] + [light] + [sound].
S1 Rainy street: Milo under awning; dolly-in; teal #1E3A4C; rain -18dB.
S2 Puddle: reflection ripples; low angle; rain -12dB.
S3 Lantern shop: paper lanterns; pan right; hum -24dB.
S4 Lighting: Milo lights lantern, bell rings; close-up; one meow; amber #FFB347 floods frame.
S5 Glow walk: lantern lights wet street; tracking; piano swells.
S6 Dawn: rain stops, lantern dims, Milo home; crane-up; hum fades.
WORKFLOW: 1) lock frame 0 + seed; 2) gen S1-S6 (Kling 2.1, CFG 0.6); 3) reject frames failing lock-check (eyes/scarf/bell); 4) grade DaVinci (teal-amber LUT, -0.3EV); 5) mix Reaper (rain -18dB, hum 220Hz); 6) QC: same cat, hum, palette, all 6.'''


def main():
    text = ENTRY
    assert 1 <= len(text) <= 1000, (
        f"Entry must contain 1–1000 characters; got {len(text)}"
    )
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(len(text))


if __name__ == "__main__":
    main()
