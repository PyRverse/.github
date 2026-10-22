"""Rebuild original PyRverse vector assets and PNG exports. Requires CairoSVG and Pillow."""
from pathlib import Path
import cairosvg
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
NAVY, TEAL, PAPER = "#171717", "#666666", "#FFFFFF"

def mark(ink=NAVY, accent=TEAL):
    # The selected identity follows the owner's reference: simple, readable type.
    return f'<text x="144" y="160" text-anchor="middle" fill="{ink}" font-family="Arial, Helvetica, sans-serif" font-size="104" font-weight="600" letter-spacing="-3">PyR</text>'

def svg(body, width=288, height=256, title="PyRverse"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img"><title>{title}</title>{body}</svg>\n'

def save(name, body):
    (ASSETS / name).write_text(body, encoding="utf-8")

def main():
    ASSETS.mkdir(exist_ok=True)
    # Square avatar version includes generous circular-crop-safe padding.
    square = svg(f'<rect width="256" height="256" fill="{PAPER}"/><g transform="translate(-16 0)">{mark()}</g>', 256, 256)
    save("logo.svg", square)
    save("logo-light.svg", svg(mark()))
    save("logo-dark.svg", svg(mark(PAPER)))
    save("favicon.svg", square)
    word = f'<text x="330" y="125" text-anchor="middle" fill="{NAVY}" font-family="Arial, Helvetica, sans-serif" font-size="86" font-weight="600" letter-spacing="-2">PyRverse</text>'
    save("wordmark.svg", svg(word, 660, 190))
    banner = f'''<rect width="1440" height="440" rx="28" fill="{PAPER}"/>
<g transform="translate(48 88) scale(.9)">{mark()}</g>
<text x="340" y="182" font-family="Arial, Helvetica, sans-serif" font-size="68" font-weight="600" letter-spacing="-2" fill="{NAVY}">PyRverse</text>
<text x="342" y="246" font-family="Arial, Helvetica, sans-serif" font-size="34" fill="{TEAL}">The R ecosystem, reimagined for Python.</text>
<text x="342" y="314" font-family="Arial, Helvetica, sans-serif" font-size="24" fill="{TEAL}">Trusted methods. Native Python. Open science.</text>'''
    save("banner.svg", svg(banner, 1440, 440))
    bridge = f'<path d="M40 64H116V96H72V160H116V192H40Z" fill="{NAVY}"/><path d="M172 64H248V192H172V160H216V96H172Z" fill="{TEAL}"/><path d="M98 112H190V144H98Z" fill="{TEAL}"/>'
    transform = f'<path d="M40 64H130L166 128L130 192H40L76 128Z" fill="{NAVY}"/><path d="M168 64A64 64 0 1 1 168 192L204 128Z" fill="{TEAL}"/>'
    for name, body in [("a-bridge", bridge), ("b-monogram", mark()), ("c-transformation", transform)]:
        save(f"concepts/{name}.svg", svg(body))
    for size in (32, 64, 128, 256, 512):
        cairosvg.svg2png(bytestring=square.encode(), write_to=str(ASSETS / f"logo-{size}.png"), output_width=size, output_height=size)
    cairosvg.svg2png(url=str(ASSETS / "banner.svg"), write_to=str(ASSETS / "banner.png"))
    sheet = Image.new("RGB", (960, 340), PAPER)
    draw = ImageDraw.Draw(sheet)
    for n, size in enumerate((32, 64, 128, 256)):
        tile = Image.open(ASSETS / f"logo-{size}.png").convert("RGBA")
        x = (n * 240) + (240 - size) // 2
        sheet.paste(tile, (x, (280-size)//2), tile)
        draw.text((n*240 + 90, 300), f"{size} x {size}", fill=NAVY)
    sheet.save(ASSETS / "size-check.png")

if __name__ == "__main__":
    main()
