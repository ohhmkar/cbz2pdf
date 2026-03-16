import argparse
import os
import re
import sys
import zipfile
from PIL import Image

try:
    from tqdm import tqdm
except ImportError:
    # Fallback to a simple pass-through if tqdm isn't installed
    def tqdm(iterable, **kwargs):
        print("Note: Install 'tqdm' for a progress bar.")
        return iterable


def natural_sort_key(s):
    """
    Sorts strings with embedded numbers naturally (e.g., "1.jpg", "2.jpg", "10.jpg").
    """
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split(r'(\d+)', s)]


def convert_cbz_to_pdf(cbz_path, output_path=None):
    if not output_path:
        output_path = os.path.splitext(cbz_path)[0] + ".pdf"

    if not os.path.exists(cbz_path):
        print(f"Error: File not found: {cbz_path}")
        sys.exit(1)

    try:
        with zipfile.ZipFile(cbz_path, "r") as z:
            # Filter for images
            file_list = z.namelist()
            images = [
                f
                for f in file_list
                if f.lower().endswith(
                    (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff")
                )
            ]

            if not images:
                print("Error: No images found in the CBZ archive.")
                sys.exit(1)

            images.sort(key=natural_sort_key)
            print(f"Found {len(images)} images.")
            first_image_name = images.pop(0)
            with z.open(first_image_name) as f:
                first_image = Image.open(f).convert("RGB")
                first_image.load()
            def image_generator():
                for filename in tqdm(images, desc="Converting", unit="page"):
                    with z.open(filename) as img_file:
                        yield Image.open(img_file).convert("RGB")

            print(f"Saving to: {output_path}")
            # Save using the generator
            first_image.save(
                output_path, save_all=True, append_images=image_generator()
            )

    except zipfile.BadZipFile:
        print("Error: The file is not a valid zip/cbz archive.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

    print("Done!")


def main():
    parser = argparse.ArgumentParser(description="Convert CBZ files to PDF.")
    parser.add_argument("cbz_file", help="Path to the CBZ file")
    parser.add_argument("-o", "--output", help="Output PDF filename (optional)")

    args = parser.parse_args()

    convert_cbz_to_pdf(args.cbz_file, args.output)


if __name__ == "__main__":
    main()
