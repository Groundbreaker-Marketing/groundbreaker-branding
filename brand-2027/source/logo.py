"""Builds the full logo files in ../logos/full-logo (SVG, PDF, PNG for each background).

The logo since 2027-01-01 (Ashley): the GM mark, then "Groundbreaker" over "Marketing" in Gloock, with a
capital M, letter spacing opened by 0.05 em so no letters touch, and Marketing at 104 against 128.
Needs: pip install fonttools uharfbuzz, and Chrome (for the PDF and PNG). Run: python3 source/logo.py
"""
import os, re, subprocess, tempfile
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'logos', 'full-logo')
FP = os.path.join(HERE, 'fonts', 'Gloock.ttf')
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
N, MT, BE, LS, W = '#0d2925', '#ddf4ec', '#8c2f47', '#cdec60', '#ffffff'
V = {'on-dark': (MT, LS), 'on-light': (N, BE), 'on-berry': (W, MT), 'one-color-dark': (N, N), 'one-color-white': (W, W)}
WIDTH, HEIGHT, TRACK = 1330, 266, 0.05
WORDS = [('Groundbreaker', 306, 124, 128), ('Marketing', 308, 236, 104)]  # text, x, baseline, size

f = TTFont(FP); gs = f.getGlyphSet(); order = f.getGlyphOrder()
font = hb.Font(hb.Face(open(FP, 'rb').read()))

def word(t, x, y, size):
    buf = hb.Buffer(); buf.add_str(t); buf.guess_segment_properties(); hb.shape(font, buf, {'kern': True, 'liga': False})
    k = size / 1000; out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        p = SVGPathPen(gs); gs[order[info.codepoint]].draw(TransformPen(p, (k, 0, 0, -k, x + pos.x_offset * k, y)))
        out.append(p.getCommands()); x += pos.x_advance * k + TRACK * size
    return ' '.join(out)

LETTERS = ' '.join(word(*w) for w in WORDS)
mark_src = open(os.path.join(HERE, '..', 'logos', 'gm-mark', 'groundbreaker-mark-on-light.svg')).read()
BODY, CUT = re.findall(r'<path fill="#\w+" d="([^"]*)"', mark_src)

def chrome(*a):
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                    f'--user-data-dir={TMP}/cp', *a], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, check=True)

TMP = tempfile.mkdtemp()
for name, (c, cut) in V.items():
    mark = f'<g transform="translate(0 10) scale(.29)"><g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{BODY}"/><path fill="{cut}" d="{CUT}"/></g></g>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
           f'role="img" aria-label="Groundbreaker Marketing">{mark}<path fill="{c}" d="{LETTERS}"/></svg>')
    p = os.path.join(OUT, f'groundbreaker-logo-{name}')
    open(p + '.svg', 'w').write(svg)
    open(TMP + '/t.html', 'w').write(f'<!doctype html><style>@page{{size:{WIDTH}px {HEIGHT}px;margin:0}}body{{margin:0}}svg{{display:block}}</style>{svg}')
    chrome('--no-pdf-header-footer', f'--print-to-pdf={p}.pdf', f'file://{TMP}/t.html')
    chrome('--default-background-color=00000000', '--force-device-scale-factor=3', f'--window-size={WIDTH},{HEIGHT}',
           f'--screenshot={p}.png', f'file://{TMP}/t.html')
    print('built', name)
