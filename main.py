"""Write the stored Kitchen Perfumery recipe to the output directory."""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "recipe.txt")
    with open(source, "rb") as handle:
        text = handle.read().decode("utf-8")
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError("recipe.txt must hold 1-800 characters of text")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
