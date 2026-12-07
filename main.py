"""Entry for make.fun's "Best AI Video Formula for Animation".

The program writes ONE text (at most 1000 characters) to
/output/entry.txt: a compact, repeatable formula for AI animation
video that locks one character, one sound and one look across
every scene, applied scene by scene to Milo the Orange Cat.
"""
import os

TEXT = (
    "LOCK-3 FORMULA. Character: one sheet (Milo: small orange tabby, big green eyes, blue knitted scarf) + seed 4242 + same ref image in every prompt. "
    "Template: '[sheet], [action], [setting], Pixar-style 3D, soft warm light, 9:16, 24fps, seed 4242'. "
    "Sound: one voice per character (Milo = same warm-meow clip), soft rain bed + gentle piano, no new SFX per scene. "
    "Music: the same piano motif every scene, rain bed ducked under meows. "
    "Quality: 9:16, 24fps, single style, slow smooth motion. "
    "Workflow: storyboard, generate, check sheet/seed/voice, grade, next scene; the first frame of each scene becomes the next scene's ref. "
    "Tools: Kling/Runway (video), ElevenLabs voice clone, CapCut (edit). "
    "APPLIED: S1 Milo walks alone in gentle rain, lantern unlit. "
    "S2 lantern glows warm gold, rain turns to sparkles. "
    "S3 Milo shares the light with friends under one big umbrella. "
    "CARRY-OVER: seed, ref image, voice clip and style tokens identical every scene; only action and setting change."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
