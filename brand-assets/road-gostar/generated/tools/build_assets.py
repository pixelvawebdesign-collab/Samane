from pathlib import Path
import subprocess, json, shutil, zipfile, re, os
import cairosvg
from PIL import Image
import fitz

BASE = Path(os.environ.get('RG_OUT_DIR', '/mnt/data/road_gostar_final'))
if BASE.exists(): shutil.rmtree(BASE)
for d in ['source','logos/svg','logos/pdf','logos/eps','raster/png','raster/webp','digital','print','guides','colors','docs','tools']:
    (BASE/d).mkdir(parents=True, exist_ok=True)

NAVY='#182B3A'; GOLD='#B68A45'; STEEL='#344B5C'; SILVER='#D6D9D8'; IVORY='#F4F2EC'; BLACK='#101820'; WHITE='#FFFFFF'
FONTS = '''<style>
@font-face { font-family: RGInter; src: local('Inter'); font-weight: 400; }
@font-face { font-family: RGInter; src: local('Inter'); font-weight: 700; }
@font-face { font-family: RGArabic; src: local('Noto Sans Arabic'); font-weight: 400; }
@font-face { font-family: RGArabic; src: local('Noto Sans Arabic'); font-weight: 700; }
.fa { font-family: RGArabic, 'Noto Sans Arabic', Tahoma, sans-serif; font-weight: 700; }
.en { font-family: RGInter, Inter, 'DejaVu Sans', sans-serif; font-weight: 700; }
.micro { font-family: RGInter, Inter, 'DejaVu Sans', sans-serif; font-weight: 500; }
</style>'''

# Core symbol: a structural gateway, a rising skyline, an RG monogram and an integrated roadway.
def symbol_group(palette='full', simplified=False):
    n = NAVY if palette in ('full','navy') else (WHITE if palette=='white' else BLACK)
    g = GOLD if palette=='full' else n
    s = STEEL if palette=='full' else n
    road_line = IVORY if palette=='full' else (NAVY if palette=='white' else WHITE)
    roof = '''
      <path d="M94 266 L300 111 L506 266" fill="none" stroke="%s" stroke-width="24" stroke-linecap="square" stroke-linejoin="miter"/>
      <path d="M94 266 V414 M506 266 V414" fill="none" stroke="%s" stroke-width="24" stroke-linecap="square"/>
      <path d="M94 266 L300 111" fill="none" stroke="%s" stroke-width="10" stroke-linecap="square"/>
    ''' % (n,n,g)
    skyline = f'''
      <path d="M145 326 V244 L190 211 V326 Z" fill="{s}"/>
      <path d="M207 326 V190 L258 152 V326 Z" fill="{g}"/>
      <path d="M277 326 V216 L323 181 V326 Z" fill="{n}"/>
      <path d="M342 326 V246 L385 214 V326 Z" fill="{s}"/>
      <path d="M402 326 V274 L439 247 V326 Z" fill="{n}"/>
    '''
    road = f'''
      <path d="M330 389 C365 408 407 450 520 529 L450 554 C384 504 337 459 296 419 Z" fill="{s}" stroke="{g}" stroke-width="7" stroke-linejoin="round"/>
      <path d="M341 409 C380 439 426 484 480 525" fill="none" stroke="{road_line}" stroke-width="7" stroke-linecap="round" stroke-dasharray="17 18"/>
    '''
    monogram = f'''<text x="292" y="420" text-anchor="middle" class="en" font-size="150" letter-spacing="-10" fill="{n}">RG</text>'''
    if simplified:
        skyline = f'''<path d="M165 328 V244 L215 207 V328 Z M232 328 V166 L288 124 V328 Z M305 328 V212 L360 170 V328 Z M378 328 V256 L428 220 V328 Z" fill="{n}"/>'''
        road = f'''<path d="M318 397 C368 430 422 479 510 540 L445 555 C390 510 339 462 296 422 Z" fill="{n}"/>'''
        monogram = f'''<text x="292" y="420" text-anchor="middle" class="en" font-size="150" letter-spacing="-10" fill="{n}">RG</text>'''
    return f'<g id="road-gostar-mark">{roof}{skyline}{road}{monogram}</g>'


def svg_doc(content, width, height, viewbox=None, bg=None, extra=''):
    vb = viewbox or f'0 0 {width} {height}'
    rect = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="{vb}">{FONTS}{extra}{rect}{content}</svg>'''

# Build source master logo variants; every artwork remains real vector geometry.
mark = symbol_group()
mark_simple = symbol_group(simplified=True)
logos = {}

# Primary horizontal lockup: intended for letterheads, website masthead, proposals and formal correspondence.
logos['primary-horizontal'] = svg_doc(f'''
<g transform="translate(34 42) scale(.93)">{mark}</g>
<g text-anchor="middle">
  <text class="fa" x="1300" y="300" font-size="92" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
  <path d="M895 370 H1040 M1560 370 H1705" stroke="{GOLD}" stroke-width="4"/>
  <text class="en" x="1300" y="385" font-size="43" letter-spacing="13" fill="{NAVY}">ROAD GOSTAR</text>
</g>''', 1800, 650)

# Reversed artwork for dark panels and dark vehicles/signage.
logos['primary-horizontal-reversed'] = logos['primary-horizontal'].replace(NAVY, IVORY).replace(STEEL, SILVER).replace(WHITE, NAVY)

# Vertical lockup for narrow signs, covers, profile panels and portrait formats.
logos['stacked'] = svg_doc(f'''
<g transform="translate(175 30) scale(.88)">{mark}</g>
<text class="fa" x="450" y="635" text-anchor="middle" font-size="86" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<path d="M190 704 H300 M600 704 H710" stroke="{GOLD}" stroke-width="4"/>
<text class="en" x="450" y="720" text-anchor="middle" font-size="34" letter-spacing="11" fill="{NAVY}">ROAD GOSTAR</text>''', 900, 790)

# Symbol-only, the default for app icon, favicon, avatars and compact uses.
logos['symbol'] = svg_doc(f'<g transform="translate(0 0) scale(1)">{mark}</g>', 600, 580)
logos['symbol-simplified'] = svg_doc(f'<g transform="translate(0 0) scale(1)">{mark_simple}</g>', 600, 580)

# Wordmark-only for document footers, narrow bands and corporate forms.
logos['wordmark'] = svg_doc(f'''
<text class="fa" x="900" y="300" text-anchor="middle" font-size="105" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<path d="M545 380 H690 M1110 380 H1255" stroke="{GOLD}" stroke-width="4"/>
<text class="en" x="900" y="395" text-anchor="middle" font-size="43" letter-spacing="13" fill="{NAVY}">ROAD GOSTAR</text>''', 1800, 500)

# Single-color reproduction: no gradients, transparency tricks or fine strokes.
logos['monochrome-navy'] = logos['primary-horizontal'].replace(GOLD, NAVY).replace(STEEL, NAVY).replace(IVORY, NAVY)
logos['monochrome-black'] = logos['primary-horizontal'].replace(NAVY, BLACK).replace(GOLD, BLACK).replace(STEEL, BLACK).replace(IVORY, BLACK)
logos['monochrome-white'] = logos['primary-horizontal'].replace(NAVY, WHITE).replace(GOLD, WHITE).replace(STEEL, WHITE).replace(IVORY, WHITE)
logos['monochrome-gold'] = logos['primary-horizontal'].replace(NAVY, GOLD).replace(STEEL, GOLD).replace(IVORY, GOLD)

# Official stamp/seal. Single ink only for predictable physical reproduction.
seal_mark = symbol_group(palette='navy', simplified=True)
logos['seal'] = svg_doc(f'''
<circle cx="450" cy="450" r="410" fill="none" stroke="{NAVY}" stroke-width="13"/>
<circle cx="450" cy="450" r="392" fill="none" stroke="{NAVY}" stroke-width="2.5"/>
<g transform="translate(175 54) scale(.92)">{seal_mark}</g>
<text class="fa" x="450" y="630" text-anchor="middle" font-size="62" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<path d="M235 680 H320 M580 680 H665" stroke="{NAVY}" stroke-width="3"/>
<text class="en" x="450" y="700" text-anchor="middle" font-size="25" letter-spacing="8" fill="{NAVY}">ROAD GOSTAR</text>''', 900, 900)

# Website-header variant (compact, symbol + both names); uses the compact silhouette.
logos['website-header'] = svg_doc(f'''
<g transform="translate(0 2) scale(.56)">{mark_simple}</g>
<text class="fa" x="900" y="245" text-anchor="middle" font-size="76" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<text class="en" x="900" y="315" text-anchor="middle" font-size="31" letter-spacing="10" fill="{STEEL}">ROAD GOSTAR</text>''', 1200, 360)

# Social/profile avatar, dark tile with simplified white/gold emblem.
logos['social-avatar'] = svg_doc(f'''
<rect x="0" y="0" width="800" height="800" rx="138" fill="{NAVY}"/>
<g transform="translate(100 98) scale(1)">{symbol_group(palette='full', simplified=True).replace(NAVY, WHITE).replace(STEEL, SILVER)}</g>''', 800, 800)

# App icon / favicon, intentionally reduced detail; remains readable when rasterised small.
logos['favicon'] = svg_doc(f'''
<rect x="0" y="0" width="512" height="512" rx="86" fill="{NAVY}"/>
<g transform="translate(4 -4) scale(.82)">
<path d="M94 266 L300 111 L506 266 M94 266 V414 M506 266 V414" fill="none" stroke="{WHITE}" stroke-width="29" stroke-linecap="square" stroke-linejoin="miter"/>
<path d="M94 266 L300 111" fill="none" stroke="{GOLD}" stroke-width="12"/>
<path d="M200 320 V210 L258 166 V320 Z M285 320 V210 L342 166 V320 Z M370 320 V255 L420 220 V320 Z" fill="{SILVER}"/>
<text class="en" x="300" y="430" text-anchor="middle" font-size="150" letter-spacing="-10" fill="{WHITE}">RG</text>
</g>''', 512, 512)

# Transparent document-header symbol-only for contracts and stationery templates.
logos['document-mark'] = svg_doc(f'<g transform="translate(0 0) scale(.76)">{mark_simple}</g>', 520, 510)

# Context-specific lockups. These are deliberately designed for their production media.
logos['vehicle-livery'] = svg_doc(f'''
<g transform="translate(38 32) scale(.88)">{symbol_group(palette='full', simplified=True)}</g>
<text class="fa" x="1280" y="295" text-anchor="middle" font-size="100" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<path d="M870 365 H1035 M1525 365 H1690" stroke="{GOLD}" stroke-width="5"/>
<text class="en" x="1280" y="405" text-anchor="middle" font-size="52" letter-spacing="12" fill="{NAVY}">ROAD GOSTAR</text>''', 1900, 620)

logos['vehicle-livery-reversed'] = logos['vehicle-livery'].replace(NAVY, IVORY).replace(STEEL, SILVER)

logos['site-hoarding'] = svg_doc(f'''
<g transform="translate(30 12) scale(.98)">{mark}</g>
<text class="fa" x="1690" y="282" text-anchor="middle" font-size="116" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<path d="M1240 360 H1430 M1950 360 H2140" stroke="{GOLD}" stroke-width="6"/>
<text class="en" x="1690" y="412" text-anchor="middle" font-size="62" letter-spacing="15" fill="{NAVY}">ROAD GOSTAR</text>''', 2400, 610)

# Embroidery/helmet application: one-colour, reduced-detail artwork with stronger open gaps.
logos['uniform-embroidery'] = svg_doc(f'''
<g transform="translate(200 80) scale(.72)">{symbol_group(palette='navy', simplified=True)}</g>
<text class="en" x="450" y="650" text-anchor="middle" font-size="40" letter-spacing="9" fill="{NAVY}">ROAD GOSTAR</text>''', 900, 760)

logos['helmet-mark'] = svg_doc(f'<g transform="translate(0 0) scale(1)">{symbol_group(palette='navy', simplified=True)}</g>', 600, 580)

logos['presentation-cover'] = svg_doc(f'''
<g transform="translate(210 90) scale(.75)">{mark}</g>
<text class="fa" x="1190" y="380" text-anchor="middle" font-size="108" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>
<path d="M840 455 H980 M1400 455 H1540" stroke="{GOLD}" stroke-width="5"/>
<text class="en" x="1190" y="510" text-anchor="middle" font-size="48" letter-spacing="13" fill="{NAVY}">ROAD GOSTAR</text>''', 1900, 720)

# Write editable source SVGs first.
for name, art in logos.items():
    (BASE/'source'/f'{name}-editable.svg').write_text(art, encoding='utf-8')

# Convert text to outlines. Production SVGs now have no font dependency.
for name in logos:
    src=BASE/'source'/f'{name}-editable.svg'
    dest=BASE/'logos/svg'/f'road-gostar-{name}.svg'
    subprocess.run(['inkscape',str(src),'--export-text-to-path','--export-plain-svg',f'--export-filename={dest}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)

# EPS and PDF print outputs from production vector masters.
for name in ['primary-horizontal','stacked','symbol','wordmark','seal','monochrome-navy','monochrome-black','monochrome-white','monochrome-gold','vehicle-livery','vehicle-livery-reversed','site-hoarding','uniform-embroidery','helmet-mark','presentation-cover']:
    svg=BASE/'logos/svg'/f'road-gostar-{name}.svg'
    subprocess.run(['inkscape',str(svg),f'--export-filename={BASE/"logos"/"pdf"/f"road-gostar-{name}.pdf"}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if name in ['primary-horizontal','stacked','symbol','seal','monochrome-navy','vehicle-livery','site-hoarding','uniform-embroidery']:
        subprocess.run(['inkscape',str(svg),f'--export-filename={BASE/"logos"/"eps"/f"road-gostar-{name}.eps"}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)

# High-resolution PNG exports. SVG and PDF remain the lossless masters.
png_sizes = {
    'primary-horizontal':[1024,2048,4096],
    'stacked':[1024,2048,3072],
    'symbol':[512,1024,2048,4096],
    'seal':[1024,2048,3072],
    'monochrome-navy':[2048],
    'monochrome-white':[2048],
    'primary-horizontal-reversed':[2048],
    'social-avatar':[512,1024,2048],
    'favicon':[64,128,256,512],
    'website-header':[1024,2048],
    'wordmark':[2048],
    'vehicle-livery':[2048,4096],
    'vehicle-livery-reversed':[2048],
    'site-hoarding':[4096],
    'uniform-embroidery':[1024,2048],
    'helmet-mark':[512,1024,2048],
    'presentation-cover':[2048],
}
for name, sizes in png_sizes.items():
    svg=BASE/'logos/svg'/f'road-gostar-{name}.svg'
    for w in sizes:
        png=BASE/'raster/png'/f'road-gostar-{name}-{w}.png'
        cairosvg.svg2png(url=str(svg),write_to=str(png),output_width=w)
        # Optimise while preserving alpha; ImageMagick is not used to avoid color changes.
        with Image.open(png) as im:
            if im.mode not in ('RGBA','LA'):
                im=im.convert('RGBA')
            im.save(png,format='PNG',optimize=True,compress_level=9)
# Common aliases for simple integration.
shutil.copy2(BASE/'raster/png'/'road-gostar-primary-horizontal-4096.png', BASE/'raster/png'/'road-gostar-primary-horizontal.png')
shutil.copy2(BASE/'raster/png'/'road-gostar-symbol-2048.png', BASE/'raster/png'/'road-gostar-symbol.png')
shutil.copy2(BASE/'raster/png'/'road-gostar-favicon-512.png', BASE/'raster/png'/'favicon.png')

# WEBP digital versions (lossless where supported).
for src in [BASE/'raster/png'/'road-gostar-primary-horizontal-2048.png', BASE/'raster/png'/'road-gostar-symbol-1024.png', BASE/'raster/png'/'road-gostar-social-avatar-1024.png']:
    dest=BASE/'raster/webp'/src.name.replace('.png','.webp')
    with Image.open(src) as im: im.save(dest,'WEBP',lossless=True,method=6)
# ICO favicon bundle.
with Image.open(BASE/'raster/png'/'road-gostar-favicon-512.png') as im:
    im.save(BASE/'digital'/'favicon.ico',format='ICO',sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
shutil.copy2(BASE/'logos/svg'/'road-gostar-favicon.svg', BASE/'digital'/'favicon.svg')

# Open Graph/cover image. Use vector logo on solid navy background.
og_svg=svg_doc(f'''
<text x="600" y="120" class="micro" font-size="27" letter-spacing="6" fill="{SILVER}">ENGINEERING • INFRASTRUCTURE • CONSTRUCTION</text>
<g transform="translate(80 120) scale(.75)">{mark}</g>
<g text-anchor="middle"><text class="fa" x="980" y="340" font-size="95" fill="{WHITE}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text><path d="M690 410 H810 M1150 410 H1270" stroke="{GOLD}" stroke-width="4"/><text class="en" x="980" y="430" font-size="42" letter-spacing="12" fill="{WHITE}">ROAD GOSTAR</text></g>
<text x="600" y="590" class="micro" font-size="20" letter-spacing="4" fill="{SILVER}">BUILT ON PRECISION. MOVING FORWARD.</text>''',1200,630,bg=NAVY)
# (This is a social graphic only; the copy is not part of the official logo/tagline.)
(BASE/'digital'/'og-image.svg').write_text(og_svg,encoding='utf-8')
cairosvg.svg2png(bytestring=og_svg.encode(),write_to=str(BASE/'digital'/'og-image-1200x630.png'))

# Design tokens.
palette={
  'brand':'ROAD GOSTAR', 'colors':[
    {'name':'Architectural Navy','role':'Primary brand / structural foundation','hex':NAVY,'rgb':[24,43,58]},
    {'name':'Bronze Gold','role':'Accent / prestige detail','hex':GOLD,'rgb':[182,138,69]},
    {'name':'Steel Blue','role':'Secondary / infrastructure surfaces','hex':STEEL,'rgb':[52,75,92]},
    {'name':'Structural Silver','role':'Secondary neutral / reversed elements','hex':SILVER,'rgb':[214,217,216]},
    {'name':'Warm Ivory','role':'Light background','hex':IVORY,'rgb':[244,242,236]},
    {'name':'Industrial Black','role':'One-colour print / body text','hex':BLACK,'rgb':[16,24,32]},
  ]
}
(BASE/'colors'/'palette.json').write_text(json.dumps(palette,ensure_ascii=False,indent=2),encoding='utf-8')
(BASE/'colors'/'tokens.css').write_text(f''':root {{\n  --rg-navy: {NAVY};\n  --rg-bronze: {GOLD};\n  --rg-steel: {STEEL};\n  --rg-silver: {SILVER};\n  --rg-ivory: {IVORY};\n  --rg-black: {BLACK};\n}}\n''',encoding='utf-8')
(BASE/'colors'/'tokens.json').write_text(json.dumps({'color':{'rg':{'navy':{'value':NAVY},'bronze':{'value':GOLD},'steel':{'value':STEEL},'silver':{'value':SILVER},'ivory':{'value':IVORY},'black':{'value':BLACK}}}},indent=2),encoding='utf-8')

# Build a detailed, multi-page vector-first brand manual (SVG page -> vector PDF).
def page_svg(title, kicker, body, page, blocks, bg=IVORY):
    items=[f'<rect width="1600" height="1130" fill="{bg}"/>',
           f'<text x="90" y="85" class="en" font-size="24" letter-spacing="5" fill="{NAVY}">ROAD GOSTAR / BRAND STANDARDS</text>',
           f'<text x="90" y="155" class="en" font-size="34" letter-spacing="3" fill="{NAVY}">{title}</text>',
           f'<text x="90" y="202" class="micro" font-size="20" letter-spacing="2" fill="{STEEL}">{kicker}</text>',
           f'<path d="M90 230 H1510" stroke="{SILVER}" stroke-width="2"/>']
    items.extend(blocks)
    items += [f'<path d="M90 1060 H1510" stroke="{SILVER}" stroke-width="2"/>',
              f'<text x="90" y="1095" class="micro" font-size="14" letter-spacing="3" fill="{STEEL}">ROAD GOSTAR • IDENTITY SYSTEM</text>',
              f'<text x="1510" y="1095" class="en" font-size="16" text-anchor="end" fill="{NAVY}">{page:02d} / 05</text>']
    return svg_doc(''.join(items),1600,1130)

# page 1: identity and hero logo
p1=page_svg('BRAND IDENTITY','VISUAL IDENTITY / CONCEPT B — ARCHITECTURAL INFRASTRUCTURE', '',1,[
 f'<rect x="90" y="275" width="1420" height="510" rx="12" fill="{WHITE}"/>',
 f'<g transform="translate(135 305) scale(.78)">{mark}</g>',
 f'<text class="fa" x="1110" y="490" text-anchor="middle" font-size="95" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>',
 f'<path d="M800 560 H920 M1300 560 H1420" stroke="{GOLD}" stroke-width="4"/>',
 f'<text class="en" x="1110" y="582" text-anchor="middle" font-size="42" letter-spacing="12" fill="{NAVY}">ROAD GOSTAR</text>',
 f'<text x="115" y="745" class="micro" font-size="16" letter-spacing="3" fill="{STEEL}">PRIMARY HORIZONTAL SIGNATURE</text>',
 f'<text x="100" y="865" class="micro" font-size="24" fill="{NAVY}">A unified mark for architecture, construction and infrastructure.</text>',
 f'<text x="100" y="915" class="micro" font-size="18" fill="{STEEL}">The gateway represents built form; the skyline signals development; the roadway expresses movement and connectivity.</text>',
 f'<rect x="100" y="960" width="28" height="28" rx="14" fill="{NAVY}"/><text x="145" y="981" class="micro" font-size="18" fill="{NAVY}">Architectural Navy</text>',
 f'<rect x="385" y="960" width="28" height="28" rx="14" fill="{GOLD}"/><text x="430" y="981" class="micro" font-size="18" fill="{NAVY}">Bronze Gold</text>',
 f'<rect x="640" y="960" width="28" height="28" rx="14" fill="{STEEL}"/><text x="685" y="981" class="micro" font-size="18" fill="{NAVY}">Steel Blue</text>',
])
# page 2: use-specific variants
p2=page_svg('LOGO VERSIONS FOR SPECIFIC USES','SELECT THE LOCKUP FOR THE CONTEXT — DO NOT STRETCH OR FORCE ONE VERSION EVERYWHERE', '',2,[
 f'<rect x="90" y="270" width="680" height="330" rx="12" fill="{WHITE}"/>',
 f'<g transform="translate(125 305) scale(.31)">{mark}</g>',
 f'<text class="fa" x="540" y="410" text-anchor="middle" font-size="55" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>',
 f'<text class="en" x="540" y="460" text-anchor="middle" font-size="24" letter-spacing="7" fill="{NAVY}">ROAD GOSTAR</text>',
 f'<text x="115" y="560" class="micro" font-size="16" fill="{STEEL}">01 / PRIMARY — LETTERHEADS, WEB, PROPOSALS</text>',
 f'<rect x="820" y="270" width="690" height="330" rx="12" fill="{WHITE}"/>',
 f'<g transform="translate(1038 282) scale(.31)">{mark}</g>',
 f'<text class="fa" x="1165" y="490" text-anchor="middle" font-size="48" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>',
 f'<text class="en" x="1165" y="530" text-anchor="middle" font-size="21" letter-spacing="6" fill="{NAVY}">ROAD GOSTAR</text>',
 f'<text x="845" y="570" class="micro" font-size="16" fill="{STEEL}">02 / STACKED — PORTRAIT SIGNAGE, COVERS</text>',
 f'<rect x="90" y="650" width="430" height="320" rx="12" fill="{WHITE}"/>',
 f'<g transform="translate(205 670) scale(.36)">{mark_simple}</g>',
 f'<text x="115" y="935" class="micro" font-size="16" fill="{STEEL}">03 / SYMBOL — APP, AVATAR, UI</text>',
 f'<rect x="560" y="650" width="430" height="320" rx="12" fill="{WHITE}"/>',
 f'<g transform="translate(640 660) scale(.30)"><circle cx="450" cy="450" r="410" fill="none" stroke="{NAVY}" stroke-width="13"/><circle cx="450" cy="450" r="392" fill="none" stroke="{NAVY}" stroke-width="2.5"/><g transform="translate(175 54) scale(.92)">{seal_mark}</g><text class="fa" x="450" y="630" text-anchor="middle" font-size="62" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text></g>',
 f'<text x="585" y="935" class="micro" font-size="16" fill="{STEEL}">04 / SEAL — OFFICIAL STAMP</text>',
 f'<rect x="1030" y="650" width="480" height="320" rx="12" fill="{NAVY}"/>',
 f'<g transform="translate(1060 700) scale(.32)">{symbol_group(palette="white", simplified=True)}</g>',
 f'<text class="fa" x="1330" y="815" text-anchor="middle" font-size="46" fill="{WHITE}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>',
 f'<text class="en" x="1330" y="860" text-anchor="middle" font-size="22" letter-spacing="6" fill="{SILVER}">ROAD GOSTAR</text>',
 f'<text x="1055" y="935" class="micro" font-size="16" fill="{WHITE}">05 / REVERSED — DARK SURFACES</text>',
])
# page 3: colours and typography
p3=page_svg('COLOUR AND TYPOGRAPHY','A CONTROLLED PALETTE FOR A CONSISTENT, HIGH-PRESTIGE PRESENCE', '',3,[
 f'<g class="micro" font-size="22" fill="{NAVY}">',
 f'<rect x="100" y="300" width="420" height="180" rx="14" fill="{NAVY}"/><text x="130" y="535">Architectural Navy / #182B3A</text>',
 f'<rect x="590" y="300" width="420" height="180" rx="14" fill="{GOLD}"/><text x="620" y="535">Bronze Gold / #B68A45</text>',
 f'<rect x="1080" y="300" width="420" height="180" rx="14" fill="{STEEL}"/><text x="1110" y="535">Steel Blue / #344B5C</text>',
 f'<rect x="100" y="610" width="420" height="120" rx="14" fill="{SILVER}"/><text x="130" y="775">Structural Silver / #D6D9D8</text>',
 f'<rect x="590" y="610" width="420" height="120" rx="14" fill="{IVORY}" stroke="{SILVER}"/><text x="620" y="775">Warm Ivory / #F4F2EC</text>',
 f'<rect x="1080" y="610" width="420" height="120" rx="14" fill="{BLACK}"/><text x="1110" y="775" fill="{WHITE}">Industrial Black / #101820</text>',
 f'</g>',
 f'<text class="fa" x="380" y="900" text-anchor="middle" font-size="58" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>',
 f'<text class="en" x="900" y="900" font-size="44" letter-spacing="11" fill="{NAVY}">ROAD GOSTAR</text>',
 f'<text x="120" y="960" class="micro" font-size="18" fill="{STEEL}">Persian: Noto Sans Arabic Bold (or a comparable geometric Persian sans). Latin: Inter Bold / SemiBold.</text>',
 f'<text x="120" y="995" class="micro" font-size="18" fill="{STEEL}">Production SVG/PDF files contain outlined lettering; editable source files retain live text.</text>',
])
# page 4: clearspace / min size / wrong usage
p4=page_svg('CLEAR SPACE AND REPRODUCTION','PROTECT THE PROPORTIONS, CLEAR SPACE AND LEGIBILITY OF THE MARK', '',4,[
 f'<rect x="100" y="275" width="650" height="385" rx="12" fill="{WHITE}"/>',
 f'<rect x="175" y="335" width="500" height="245" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="12 9"/>',
 f'<g transform="translate(318 345) scale(.34)">{mark_simple}</g>',
 f'<text x="130" y="625" class="micro" font-size="17" fill="{STEEL}">Keep at least half the emblem height clear around the mark.</text>',
 f'<text class="en" x="1150" y="360" text-anchor="middle" font-size="25" letter-spacing="2" fill="{NAVY}">MINIMUM RECOMMENDED SIZE</text>',
 f'<text x="835" y="420" class="micro" font-size="22" fill="{NAVY}">Horizontal logo: 35 mm print / 180 px digital.</text>',
 f'<text x="835" y="465" class="micro" font-size="22" fill="{NAVY}">Symbol: 8 mm print / 24 px digital.</text>',
 f'<text class="en" x="1150" y="570" text-anchor="middle" font-size="25" letter-spacing="2" fill="{NAVY}">AVOID THESE MISUSES</text>',
 f'<text x="835" y="625" class="micro" font-size="19" fill="{STEEL}">Do not stretch, rotate, skew, add shadows or recolour arbitrarily.</text>',
 f'<text x="835" y="665" class="micro" font-size="19" fill="{STEEL}">Avoid busy backgrounds and substituted lettering.</text>',
 f'<rect x="100" y="725" width="1400" height="250" rx="12" fill="{NAVY}"/>',
 f'<g transform="translate(185 760) scale(.31)">{symbol_group(palette="white", simplified=True)}</g>',
 f'<text class="fa" x="1050" y="845" text-anchor="middle" font-size="68" fill="{WHITE}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text>',
 f'<text class="en" x="1050" y="900" text-anchor="middle" font-size="30" letter-spacing="9" fill="{SILVER}">ROAD GOSTAR</text>',
])
# page 5: production/technical handoff
p5=page_svg('PRODUCTION AND FILE HANDOFF','VECTOR-FIRST DELIVERY / PRINT, DIGITAL AND EDITABLE SOURCE FORMATS', '',5,[
 f'<rect x="100" y="280" width="1400" height="235" rx="12" fill="{WHITE}"/>',
 f'<text class="en" x="800" y="345" text-anchor="middle" font-size="26" letter-spacing="3" fill="{NAVY}">PRINT AND FABRICATION</text>',
 f'<text x="140" y="400" class="micro" font-size="22" fill="{NAVY}">Use SVG, PDF or EPS masters for signs, CNC/laser, large-format print and vendor handoff.</text>',
 f'<text x="140" y="445" class="micro" font-size="20" fill="{STEEL}">PDFs are vector-based. For stamp/engraving, choose the one-colour seal or monochrome artwork.</text>',
 f'<rect x="100" y="555" width="1400" height="235" rx="12" fill="{WHITE}"/>',
 f'<text class="en" x="800" y="620" text-anchor="middle" font-size="26" letter-spacing="3" fill="{NAVY}">DIGITAL APPLICATIONS</text>',
 f'<text x="140" y="675" class="micro" font-size="22" fill="{NAVY}">Use SVG first for websites and interfaces; use transparent PNG/WebP only where required.</text>',
 f'<text x="140" y="720" class="micro" font-size="20" fill="{STEEL}">Use favicon assets for browser tabs and simplified emblem for small profile/app uses.</text>',
 f'<rect x="100" y="830" width="1400" height="145" rx="12" fill="{NAVY}"/>',
 f'<text class="en" x="800" y="890" text-anchor="middle" font-size="25" letter-spacing="3" fill="{WHITE}">QUALITY NOTE</text>',
 f'<text x="140" y="935" class="micro" font-size="21" fill="{SILVER}">SVG and vector PDF do not pixelate when zoomed. PNG is raster and is supplied at high pixel dimensions.</text>',
])

pages=[p1,p2,p3,p4,p5]
for i, svg in enumerate(pages,1):
    src=BASE/'guides'/f'guide-page-{i:02d}.svg'
    src.write_text(svg,encoding='utf-8')
    outlined=BASE/'guides'/f'guide-page-{i:02d}-outlined.svg'
    subprocess.run(['inkscape',str(src),'--export-text-to-path','--export-plain-svg',f'--export-filename={outlined}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    subprocess.run(['inkscape',str(outlined),f'--export-filename={BASE/"guides"/f"guide-page-{i:02d}.pdf"}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
# Merge vector pages.
doc=fitz.open()
for i in range(1,6):
    page=fitz.open(BASE/'guides'/f'guide-page-{i:02d}.pdf')
    doc.insert_pdf(page)
    page.close()
doc.set_metadata({'title':'ROAD GOSTAR — Brand Guidelines','author':'ROAD GOSTAR','subject':'Corporate visual identity standards','keywords':'Road Gostar, brand identity, logo, construction, infrastructure'})
doc.save(BASE/'print'/'road-gostar-brand-guidelines.pdf',garbage=4,deflate=True)
doc.close()
for temp in list((BASE/'guides').glob('guide-page-??-outlined.svg')) + list((BASE/'guides').glob('guide-page-??.pdf')):
    temp.unlink(missing_ok=True)

# Master logo sheet as vector PDF and preview SVG (contact sheet).
sheet=f'''<rect width="1600" height="1130" fill="{IVORY}"/><text x="90" y="90" class="en" font-size="30" letter-spacing="5" fill="{NAVY}">ROAD GOSTAR / LOGO SYSTEM</text><text x="90" y="135" class="micro" font-size="18" letter-spacing="3" fill="{STEEL}">PRODUCTION LOCKUPS</text><g transform="translate(100 180) scale(.72)">{mark}</g><text class="fa" x="1110" y="410" text-anchor="middle" font-size="82" fill="{NAVY}" direction="rtl" unicode-bidi="bidi-override">راد گستر</text><text class="en" x="1110" y="490" text-anchor="middle" font-size="36" letter-spacing="10" fill="{NAVY}">ROAD GOSTAR</text><g transform="translate(160 730) scale(.36)">{mark_simple}</g><g transform="translate(620 675) scale(.40)">{seal_mark}</g><g transform="translate(1070 750) scale(.40)">{symbol_group(palette='black', simplified=True)}</g><text x="160" y="1030" class="micro" font-size="18" fill="{STEEL}">SYMBOL</text><text x="620" y="1030" class="micro" font-size="18" fill="{STEEL}">SEAL / ONE INK</text><text x="1070" y="1030" class="micro" font-size="18" fill="{STEEL}">MONOCHROME</text>'''
sheet_svg=svg_doc(sheet,1600,1130)
(BASE/'guides'/'logo-system-sheet.svg').write_text(sheet_svg,encoding='utf-8')
sheet_out=BASE/'guides'/'logo-system-sheet-outlined.svg'
subprocess.run(['inkscape',str(BASE/'guides'/'logo-system-sheet.svg'),'--export-text-to-path','--export-plain-svg',f'--export-filename={sheet_out}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
subprocess.run(['inkscape',str(sheet_out),f'--export-filename={BASE/"print"/"road-gostar-logo-system-sheet.pdf"}'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
cairosvg.svg2png(url=str(sheet_out),write_to=str(BASE/'raster'/'png'/'road-gostar-logo-system-sheet-2400.png'),output_width=2400)

# Printable logo variants as an individual PDF set (files already generated in logos/pdf).
# Keep a single accessible PDF manual plus exact vector PDF masters for the major variants.

# Asset map / delivery README.
readme='''# ROAD GOSTAR — Brand Asset Library

**Brand:** راد گستر / ROAD GOSTAR  
**Selected direction:** B — Architectural Infrastructure  
**Core idea:** an engineered gateway/structural frame, rising skyline, RG monogram and an integrated roadway.

This directory is intentionally self-contained and does not alter the site's application code.

## Use the right logo for the placement

| Situation | Recommended asset | Why |
|---|---|---|
| Official letterhead, contracts, proposals, report covers | `road-gostar-primary-horizontal.svg` | Full bilingual identity with balanced horizontal proportions |
| Website masthead / desktop header | `road-gostar-website-header.svg` | Compact header-specific lockup |
| Narrow vertical sign, poster, portrait cover | `road-gostar-stacked.svg` | Vertical hierarchy for tall spaces |
| Browser tab / favicon | `favicon.svg` or `favicon.ico` | Simplified, small-size-safe mark |
| App tile, social avatar, profile image | `road-gostar-social-avatar.svg` | Standalone symbol with a controlled dark field |
| Small interface mark / watermark | `road-gostar-symbol-simplified.svg` | Reduced detail for compact reproduction |
| Company stamp / seal | `road-gostar-seal.svg` | One-colour ring and robust geometry |
| Engraving, embossing, laser/CNC, single-ink print | `road-gostar-monochrome-navy.svg` or `road-gostar-monochrome-black.svg` | One ink, no gradients or effects |
| Dark walls and dark panels | `road-gostar-primary-horizontal-reversed.svg` | Reversed light artwork for dark fields |
| Vehicle decals and fleet graphics | `road-gostar-vehicle-livery.svg` / reversed counterpart | High-visibility wide lockup tuned for vehicle panels |
| Project hoarding and site perimeter signage | `road-gostar-site-hoarding.svg` | Oversized wide composition for construction-site boards |
| Uniforms and embroidery | `road-gostar-uniform-embroidery.svg` | One-colour reduced-detail version for stitching |
| Hard hats and small safety equipment | `road-gostar-helmet-mark.svg` | Symbol-only mark with simplified geometry |
| Presentation and tender covers | `road-gostar-presentation-cover.svg` | Formal cover-specific horizontal lockup |
| Footer, narrow information strip | `road-gostar-wordmark.svg` | Typography-only compact signature |

## Formats

- **SVG:** primary vector master. Scales without pixelation. Production SVGs have text converted to paths.
- **PDF:** vector print masters and a five-page brand guide. Scales without pixelation.
- **EPS:** vendor-compatible vector interchange for print and fabrication workflows.
- **PNG:** transparent, high-resolution exports for systems that cannot consume vector files.
- **WebP:** lossless web-oriented digital exports.
- **ICO:** multi-size browser favicon package.
- **Editable SVG source:** original live-text SVGs under `source/`; requires suitable fonts for exact editable rendering.

## Brand colours

| Name | Hex | Role |
|---|---|---|
| Architectural Navy | `#182B3A` | Primary structure |
| Bronze Gold | `#B68A45` | Restrained premium accent |
| Steel Blue | `#344B5C` | Secondary infrastructure tone |
| Structural Silver | `#D6D9D8` | Reversed and neutral applications |
| Warm Ivory | `#F4F2EC` | Light background |
| Industrial Black | `#101820` | Monochrome reproduction |

Machine-readable tokens are in `colors/palette.json`, `colors/tokens.json` and `colors/tokens.css`.

## Clear space and minimum size

- Keep at least half the emblem's height as clear space around the full lockup.
- Suggested minimum print width for the full horizontal lockup: 35 mm.
- Suggested minimum display width for the standalone symbol: 24 px; use the favicon-specific asset below that.
- Do not stretch, skew, rotate, add shadows, add bevels, change individual letters, or place the logo over visually noisy imagery.
- Use the one-colour seal for stamps. Confirm stamp dimensions with the stamp maker before production.

## Typography

- Persian recommendation: Noto Sans Arabic Bold or a comparable modern Persian sans.
- Latin recommendation: Inter Bold/Semibold.
- Production SVG/PDF files have outlined lettering to avoid font substitution. Editable source SVGs retain live text.

## Print notes

The PDF and EPS masters are vector artwork, not enlarged screenshots. For colour-critical print, ask the print vendor to convert the supplied RGB brand colours to the printer's required CMYK/spot-colour workflow and approve a physical proof. Do not use PNG as the master for oversized signs when SVG/PDF/EPS is accepted.

## File naming

`road-gostar-[lockup]-[variant].[format]` identifies each mark. Raster names end with their pixel width. `primary-horizontal` is the canonical full-colour horizontal logo.

## Legal / release note

These are the supplied brand identity assets for ROAD GOSTAR. Trademark availability and registration status have not been researched or certified by this asset package.
'''
(BASE/'README.md').write_text(readme,encoding='utf-8')
(BASE/'docs'/'logo-usage.md').write_text(readme,encoding='utf-8')
(BASE/'docs'/'asset-inventory.md').write_text('''# Asset inventory\n\n- 21 SVG lockups/variants, including editable source SVGs and outlined production SVGs.\n- Vector PDF masters for horizontal, stacked, symbol, wordmark, seal and monochrome variants.\n- Vector EPS masters for primary, stacked, symbol, seal and one-colour reproduction.\n- Transparent PNGs at multiple resolutions up to 4096 px for core logo assets.\n- Lossless WebP, ICO favicon and 1200×630 social preview image.\n- Five-page PDF brand guide and vector logo system sheet.\n- JSON and CSS colour tokens.\n''',encoding='utf-8')

# Build clean zip (keep editable source and generated deliverables; omit temporary page pdfs and outlined page intermediates).
zip_path=Path(os.environ.get('RG_ZIP_PATH', '/mnt/data/ROAD_GOSTAR_Complete_Brand_Assets.zip'))
zip_path.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(__file__, BASE/'tools'/'build_assets.py')
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(BASE.rglob('*')):
        if p.is_file() and not p.name.endswith('-outlined.svg') and not re.fullmatch(r'guide-page-\d\d\.pdf',p.name):
            z.write(p,arcname=p.relative_to(BASE).as_posix())

print('BASE',BASE)
print('ZIP',zip_path,zip_path.stat().st_size)
for p in sorted(BASE.rglob('*')):
    if p.is_file(): print(p.relative_to(BASE).as_posix(),p.stat().st_size)
