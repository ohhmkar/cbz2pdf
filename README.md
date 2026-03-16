# cbz2pdf

A simple specific-purpose Python script to convert Comic Book ZIP (CBZ) files into PDF documents.

## Requirements

- Python 3.x
- [Pillow](https://python-pillow.org/)
- [tqdm](https://github.com/tqdm/tqdm) (optional, for progress bar)

## Installation

1. Clone this repository or download the script.
2. Install the required dependencies:

```bash
pip install Pillow tqdm
```

## Usage

Run the script from the command line, providing the path to your `.cbz` file:

```bash
python cbz2pdf.py "path/to/your/comic.cbz"
```

You can optionally specify a custom output filename:

```bash
python cbz2pdf.py "comic.cbz" -o "custom_output.pdf"
```

The script will generate a PDF file with the same name as the input file in the same directory (e.g., `comic.pdf`).

## How it works

1. It extracts the images from the `.cbz` archive
2. It sorts the images alphabetically.
3. It converts them to PDF format using the Pillow library.

## Made by

[ohhmkar](https://github.com/ohhmkar)
