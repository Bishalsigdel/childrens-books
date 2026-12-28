#!/usr/bin/env python3
"""Generate the book pictures from arvid.jpeg with the OpenAI image edit API.

Setup (once):
    pip3 install openai
    export OPENAI_API_KEY="your key"          # keep the key out of files and chat

Test with the cover only (one image, check the likeness first):
    python3 generate_images.py --only cover_red_ball

Then generate everything that is still missing:
    python3 generate_images.py

Options:
    --force        regenerate files that already exist
    --only NAME    generate just one picture (file name without .png)
    --model NAME   override the model (or set OPENAI_IMAGE_MODEL)
"""
import argparse
import base64
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFERENCE = HERE / "arvid.jpeg"
DEFAULT_MODEL = "gpt-image-2.6-flare"

CHARACTER = (
    "Use the boy in the reference image as the main character and keep his face, hair, skin tone, eyes and "
    "navy sweatshirt exactly the same: Pixar-style 3D animated toddler boy, about 2 years old, warm tan skin, "
    "short dark brown-black hair swept to the side, large round brown eyes with long lashes, thick dark "
    "eyebrows, rosy cheeks, small rounded nose, navy blue crew-neck sweatshirt with a small blue ringed planet "
    "patch and a small red ringed planet patch. Soft golden-hour lighting, shallow depth of field, cinematic "
    "3D animated movie render, warm colors, children's picture book illustration, square composition. "
    "No text, no letters, no watermark. Scene: "
)

SCENES = {
    "cover_red_ball": "Smiling happily, hugging a bright red ball to his chest, standing on a sunny green hill with flowers and soft clouds. Full body.",
    "page1_morning_sun": "Standing on a grassy hill at sunrise, both arms stretched high above his head toward a big warm glowing sun, joyful face, golden light rays. Full body.",
    "page2_berries": "Sitting at a wooden kitchen table, pointing one finger at a plate with one red strawberry and two blueberries, window light behind him, curious smile.",
    "page3_puddle": "Wearing a blue raincoat with hood and red rain boots, stepping toward a puddle on a rainy day, looking at a butterfly nearby, a small snail beside the puddle, gentle smile. Full body.",
    "page4_blocks": "Kneeling on a playroom rug, holding a yellow wooden block, sorting red, yellow and blue blocks into three matching baskets, concentrating happily.",
    "page5_sizes": "Standing between a very tall tree and a small bush, golden-hour light, his long shadow stretching across the grass, one arm raised pointing up at the tall tree. Full body.",
    "page6_animals": "Standing in a farm yard with one hand cupped near his ear, listening, a friendly cow, a small blue bird on a fence post and an orange cat nearby. Full body.",
    "page7_sharing": "Sitting on a red-and-white picnic blanket in a park, offering half a cookie to a teddy bear sitting next to him, kind smile.",
    "page8_washing": "Standing on a small stool at a bathroom sink, scrubbing soapy hands under running water, soap bubbles floating, happy face.",
    "page9_tidy": "In a cozy playroom, carrying a yellow toy duck toward an open toy box, a bookshelf with colorful books and a neat row of shoes nearby.",
    "page10_moonlight": "Lying in bed under a blue star-patterned blanket, eyes closed, sleepy smile, hugging a teddy bear, moon and stars glowing through the window at night.",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only")
    ap.add_argument("--model", default=os.environ.get("OPENAI_IMAGE_MODEL", DEFAULT_MODEL))
    args = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        sys.exit("Set OPENAI_API_KEY in your terminal first (export OPENAI_API_KEY=...).")
    if not REFERENCE.exists():
        sys.exit(f"Reference photo not found: {REFERENCE}")
    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("Run: pip3 install openai")

    names = [args.only] if args.only else list(SCENES)
    unknown = [n for n in names if n not in SCENES]
    if unknown:
        sys.exit(f"Unknown picture name: {unknown}. Choose from: {', '.join(SCENES)}")

    client = OpenAI()
    for name in names:
        out = HERE / f"{name}.png"
        if out.exists() and not args.force:
            print(f"skip   {out.name} (exists; use --force to redo)")
            continue
        print(f"making {out.name} with {args.model} ...", flush=True)
        try:
            with open(REFERENCE, "rb") as ref:
                result = client.images.edit(
                    model=args.model,
                    image=[ref],
                    prompt=CHARACTER + SCENES[name],
                    size="1024x1024",
                    quality="high",
                )
        except Exception as exc:  # report and continue with the next picture
            print(f"FAILED {name}: {exc}")
            continue
        out.write_bytes(base64.b64decode(result.data[0].b64_json))
        print(f"saved  {out.name}")


if __name__ == "__main__":
    main()
