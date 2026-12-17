# studio-core

Core library and `studio` command-line tool for the AI-assisted manhwa studio.
See `../docs/research/09-system-design.md` for where this fits.

## Install (Windows)

1. Install Python 3.11+ from python.org (tick "Add python.exe to PATH").
2. In PowerShell, from the repository folder:
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -e "studio-core[dev]"
   ```
3. Check it works: `pytest studio-core` should report all tests passing.

## `studio scan`: paper sketch to Krita layer

Turns a phone photo of a pencil or ink sketch into a **transparent PNG line layer**:

1. applies the phone's rotation (EXIF)
2. finds the sheet and straightens it (perspective correction)
3. removes uneven lighting and shadows
4. turns darkness into opacity: paper becomes transparent, ink opaque, pencil greys partly opaque

```powershell
studio scan sketch.jpg                    # writes sketch_lines.png next to it
studio scan sketch.jpg --width 1600       # match the studio's 1600 px working width
studio scan sketch.jpg --binary           # pure black/transparent (good for inked pages)
studio scan sketch.jpg --no-straighten    # photo is already cropped to the drawing
studio scan sketch.jpg -o rough_p04.png   # choose the output name
```

On a 12 MP phone photo it takes about 1 second (measured on the dev machine).

### Import into Krita
- **Layer → Import/Export → Import Layer…** and choose the PNG, or drag the PNG onto an open canvas.
- To ink or redraw over your rough: lower the layer's opacity to about 30–40%, lock it, and draw on a new layer above it.

### Photo tips
- Lay the sheet flat on a **darker surface** (table, cloth) with **all four corners visible**. That is how the sheet is found.
- Shoot from roughly above, in even daylight if possible. Avoid flash glare.
- If the sheet isn't found (corners cut off, light background), the tool still works without straightening. Crop the photo first or pass `--no-straighten`.

### Known limitations
- Perspective correction keeps the longest edges, so a steeply angled photo comes out a few percent squashed (about 4–5% at a strong tilt in tests). Shoot from directly above when proportions matter.
- Filled dark areas larger than about 1/5 of the sheet's short side may be partly lightened.
- Coloured pencil is converted to grey. Only darkness is kept.

## Development
Test-first. Run `pytest studio-core` before every commit. Tests use synthetic images with hand-derived expectations (`tests/conftest.py`).
