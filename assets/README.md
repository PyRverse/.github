# PyRverse identity

The selected identity is a simple **PyR** typographic mark with a **PyRverse** wordmark. Black type, white space, and restrained gray secondary text follow the owner's preferred reference. There are no language mascots, interlocking symbols, or decorative scientific motifs.

- `logo.svg` and `logo-{32,64,128,256,512}.png`: square black-on-white avatar, with safe padding.
- `logo-light.svg`: transparent dark type for light surfaces.
- `logo-dark.svg`: transparent white type for dark surfaces.
- `wordmark.svg`: editable project name.
- `banner.svg` and `banner.png`: clean 1440 × 440 README banner.
- `favicon.svg`: square text mark.
- `size-check.png`: 32, 64, 128, and 256 pixel inspection sheet.
- `concepts/`: exploratory alternatives, not the selected identity.

The source is [`scripts/build_brand.py`](../scripts/build_brand.py). It uses SVG text with the system font stack Arial/Helvetica/sans-serif. The SVG remains editable; PNGs are committed for consistent raster rendering. Font metrics may differ across machines. Install CairoSVG 2.9.0 and Pillow 12.2.0 in an isolated environment, then run `python scripts/build_brand.py` from this repository. PNG metadata contains no private paths. Review rendered output before updating the avatar.

Initial concept exploration used the built-in image generator to compare Bridge, Monogram, and Transformation concepts. The prompt requested original, flat, navy/teal scientific-computing marks without official Python/R assets. That direction was superseded by the owner's simpler typographic reference. All current production assets are generated directly from SVG source.

The banner is available for reuse; the live profile uses native text and a theme-aware mark to stay readable on narrow displays. Preserve clear space and contrast. Do not imply official endorsement or affiliation by using these assets.
