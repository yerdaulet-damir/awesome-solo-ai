# Give a coding agent a page list to check a returned PDF

You asked for one illustration to change. The designer returned a book with the same number of pages. Before you review the artwork, check whether a second page changed. Run the comparison locally and give the agent just the page counts and positions.

## Setup

Use a terminal with [Python 3.10 or later](https://www.python.org/downloads/) in an empty folder. Download the [standalone exercise](https://github.com/ichbinhyeok/pyoji-paperback-proof) and inspect `compare.py`. The checks work without a hosted agent. An optional coding assistant can help inspect the report under its own account and usage terms.

Use the two synthetic PDFs from the exercise. Save [the original](https://pyoji.com/tools/interior-art) as `original.pdf` and [the return](https://pyoji.com/tools/interior-art-revised) as `returned.pdf`. The downloads are free and need no account. Keep real manuscripts out of the agent workspace.

## Steps

1. Record the approved page list before running the comparison. Four opening pages and blank backs put drawing 13 at PDF position 4 + 2 × 13 − 1 = 29.
2. Install the [renderer](https://pymupdf.readthedocs.io/en/latest/installation.html) in a fresh virtual environment. The install needs network access. The comparison runs locally.

   ```sh
   python -m pip install "PyMuPDF==1.28.0"
   python -B compare.py 29 --pdf original.pdf returned.pdf
   ```

3. Use the following instruction with a coding agent, or run the check yourself. No file access beyond the local script or network access is needed for this step.

   > The original and return each have 104 PDF pages. The author requested page 29. An independent renderer detected changes at 29 and 31. Run only `python -B compare.py 29 --counts 104 104 29,31`. Report the exit code, any missing or unexpected positions and a question for the author. Do not approve the artwork or edit the allowed list.

## Check the result

Both commands produce a hold with exit 1. Page 31 changed outside the brief. No requested page is missing. Ask whether the artist should restore page 31. Check pages 29, 30, 31 and 32 in a separate PDF reader. A stray mark on page 29 could satisfy a page-level comparison.

Run `python -B compare.py none --pdf original.pdf original.pdf` as a control. Expect exit 0 with an empty change list.

## If it fails

The first exit 1 is deliberate. If a coding agent retries until the command returns 0, it could hide a real correction. Keep the original brief fixed. Run `python -B compare.py 29 --counts 104 106 29` to reproduce a different hold. In that case, locate the inserted pages before comparing positions. Exit 2 means the check did not finish.

## Sources and test notes

I make Pyoji and maintain the linked exercise. I tested the commands with Python 3.14.3 and PyMuPDF 1.28.0 on Windows on December 31, 2026. The comparison uses a 72 dpi rendering. Tiny changes and print-only differences can escape detection. Agent responses vary. This check does not measure print quality.

The guide links to external code and practice files. It contains no PDF library or artwork. See the [Python license](https://docs.python.org/3/license.html) and [PyMuPDF licensing options](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright).
