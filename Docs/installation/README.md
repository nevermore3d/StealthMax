# StealthMax Assembly Manual: editing guide

This folder holds the StealthMax Assembly Manual and the script that builds its PDF.

| File | Purpose |
| --- | --- |
| [StealthMax_Manual.md](StealthMax_Manual.md) | The manual. This is the source: edit this file. |
| [StealthMax_Manual.pdf](StealthMax_Manual.pdf) | Generated from the Markdown. Don't edit it by hand. |
| [build_pdf.py](build_pdf.py) | Builds the PDF from the Markdown. |

Images used by the manual live in [`assets/docs/`](../../assets/docs/). Images made only for this manual go in [`assets/docs/installation/`](../../assets/docs/installation/).

## Making a change

1. Fork the repository and create a branch.
2. Edit `StealthMax_Manual.md`. Follow the conventions below.
3. Rebuild the PDF (see [Building the PDF](#building-the-pdf)).
4. Open the new PDF and check the pages you changed. Make sure no heading sits alone at the bottom of a page and no image is cut off.
5. Commit the Markdown, the rebuilt PDF and any new images together, then open a pull request. In the description, say what changed and where the information came from (official wiki, BOM, Discord, your own build).

## Building the PDF

You need Python 3.9 or later and Google Chrome or Chromium.

```sh
# one-time setup, from the repository root
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install markdown pillow beautifulsoup4

# build (reads and writes the files next to the script)
python3 Docs/installation/build_pdf.py
```

The script prints the path and size of the PDF it wrote. To build somewhere else, pass the paths explicitly: `python3 Docs/installation/build_pdf.py <manual.md> <output.pdf>`.

If it reports `Chrome/Chromium not found`, point it at your browser:

```sh
CHROME="/path/to/chrome" python3 Docs/installation/build_pdf.py
```

The `.venv` folder is listed in `.gitignore`, so git ignores it.

## Conventions

- **Tags.** Mark steps that only apply to one build with **[300]**, **[S]**, **[BPM]** or **[DOPM]**. Untagged steps apply to every build.
- **Keep it short.** One action per step, with bold quantities and screw sizes (e.g. **4× M3×6 BHCS**).
- **Part names.** Leave out the `M_`/`S_` prefix (`2.0_MainChamber`, not `M_2.0_MainChamber.stl`) unless the part exists in only one size.
- **Images.** Use HTML `<img>` tags with relative paths and a percentage width, so they render on GitHub and in the PDF:

  ```html
  <img src="../../assets/docs/DOPM/example.png" alt="Short description" width="32%">
  ```

  Three images side by side at `32%` each is the usual layout. The `alt` text is required.
- **Nested lists.** Indent with 4 spaces, or the PDF flattens them.
- **Links between sections.** Use GitHub-style anchors (`[2.2](#22-hardware)`). The PDF uses the same anchors, so links work in both.
- **Sources.** Quantities and pinouts must match the official [BOM / Print Guide](https://bit.ly/NevermoreStealthMaxBOM) and [wiki](https://github.com/nevermore3d/StealthMax/wiki). If you change one, say where the new value came from in your pull request.

## PDF layout

The page layout lives in `build_pdf.py`:

- Each heading is kept on the same page as the start of its content, so a heading is never left alone at the bottom of a page.
- Section 10C starts on a new page so its diagram can sit beside the steps. If you rename that heading, update the `10c-voron-switchwire-dopm` rule in the script's CSS.
- Images are downscaled to JPEG (at most 1100 px) to keep the PDF small. The originals in `assets/` are not changed.
