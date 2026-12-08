"""Layout, helpers and site registry for Trade Charts (static MPA generator)."""
import os, json, html, re, datetime, hashlib, base64

SITE_URL = os.environ.get('TC_SITE_URL', 'https://mydevspace2.github.io/trade-charts').rstrip('/')
BASE = os.environ.get('TC_BASE', '/trade-charts').rstrip('/')
GSV = os.environ.get('TC_GSV', 'PBIzVZ_WTR9JENZ2TnCvFsTs3YWHua2ZJY0Cq2uO-6k')
CNAME = os.environ.get('TC_CNAME', '')
SITE_NAME = 'Trade Charts'
UPDATED = os.environ.get('TC_UPDATED', '2026-11-13')
UPDATED_H = datetime.date.fromisoformat(UPDATED).strftime('%B %-d, %Y')
ASSET_V = '3'
INDEXNOW_KEY = '7f3c1e9a2b8d4f60a1c5e7b9d3f2a4c6'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('TC_OUT', os.path.join(HERE, '..', 'out'))

PAGES = []  # registry: dict(path, title, desc, section, words)

# <title>/og:title overrides (<= 60 chars) for pages whose H1/headline is longer. The H1 and Article headline stay as written.
SEO_TITLES = {
 '/blog/wire-size-for-70-amp-breaker/': 'Wire Size for a 70 Amp Breaker (4 AWG Cu, 2 AWG Al)',
 '/blog/wire-size-for-80-amp-breaker/': 'Wire Size for an 80 Amp Breaker (3 AWG Cu, 1 AWG Al)',
'/blog/wire-size-for-90-amp-breaker/': 'Wire Size for a 90 Amp Breaker (2 AWG Cu, 1/0 AWG Al)',
'/blog/how-many-12-awg-wires-in-1-2-emt/': 'How Many 12 AWG Wires Fit in 1/2 Inch EMT? (Answer: 9)',
    '/1-1-4-pvc-conduit-fill/': '1-1/4" PVC Sch 40 Conduit Fill: How Many Wires Fit? (NEC)',
    '/blog/60c-75c-90c-ampacity-columns-explained/': '60\u00b0C vs 75\u00b0C vs 90\u00b0C Ampacity Columns (NEC 110.14(C))',
    '/blog/a2l-tools-leak-detectors-recovery-machines/': 'A2L Tools: Leak Detectors, Recovery Machines, What Changes',
    '/blog/ampacity-derating-bundled-conductors/': 'Ampacity Derating for Bundled Conductors (NEC 310.15(C)(1))',
    '/blog/box-fill-calculation-step-by-step/': 'Box Fill Calculation Step by Step (NEC 314.16)',
    '/blog/bradford-white-serial-number-year-letter-code/': 'Bradford White Serial Number: 20-Year Letter Code Explained',
    '/blog/charging-a-heat-pump-in-heating-mode/': 'Charging a Heat Pump in Heating Mode: Rules of Thumb',
    '/blog/conduit-offset-angles-30-45-22-5/': 'Conduit Offset Angles: 30\u00b0 vs 45\u00b0 vs 22.5\u00b0 Multipliers',
    '/blog/csst-sizing-ehd-numbers-explained/': 'CSST Sizing and EHD Numbers Explained (Worked Example)',
    '/blog/detached-garage-subpanel-wire-size/': 'Sizing Wire for a Detached Garage Subpanel (60 A, 100 ft)',
    '/blog/how-old-is-my-ac-unit-serial-number/': 'How Old Is My AC Unit? Serial Number Basics for 5 Brands',
    '/blog/mig-settings-without-a-door-chart/': 'MIG Settings Without a Door Chart: Amps, Wire Speed, Volts',
    '/blog/non-condensables-high-standing-pressure/': 'Non-Condensables: High Standing and Head Pressure Explained',
    '/blog/printable-trade-reference-which-charts-to-carry/': 'Printable Truck Reference: Which Charts to Carry',
    '/blog/propane-vs-natural-gas-pipe-sizing/': 'Propane vs Natural Gas Pipe Sizing: Same House Example',
    '/blog/r454b-service-basics/': 'R-454B Service Basics for R-410A Techs: Pressures & Tools',
    '/liquid-tight-conduit-fill-chart/': 'Liquid-tight (LFMC) Conduit Fill Chart: Max THHN & XHHW',
    '/mig-welding-settings-calculator/': 'MIG Welder Settings Calculator: Amps & Wire Speed',
    '/natural-gas-pipe-sizing-chart-0-3-inch-drop/': 'Natural Gas Pipe Sizing Chart: Black Iron, 0.3 in. w.c. Drop',
    '/natural-gas-pipe-sizing-chart/': 'Natural Gas Pipe Sizing Chart: Black Iron, 0.5 in. w.c. Drop',
    '/propane-gas-pipe-sizing-chart/': 'Propane Gas Pipe Sizing Chart: Black Iron, 11 in. w.c.',
    '/pvc-conduit-fill-chart/': 'PVC Schedule 40 Conduit Fill Chart: Max THHN & XHHW Wires',
    '/pvc-schedule-80-conduit-fill-chart/': 'PVC Schedule 80 Conduit Fill Chart: Max THHN & XHHW Wires',
    '/rigid-conduit-fill-chart/': 'Rigid (RMC) Conduit Fill Chart: Max THHN & XHHW Wires',
}
LONG_TITLES = []  # filled by page(): titles over 60 chars without an override (printed by build.py)

ORG_ID = None  # set below (needs abs_url)

def human_date(iso):
    return datetime.date.fromisoformat(iso).strftime('%B %-d, %Y')

def editorial_html(reviewed):
    """'Editorial team / How we build these tools' box (no invented people: the publisher is the site itself)."""
    return (f'<aside class="editorial" aria-labelledby="ed-h"><h2 id="ed-h">Editorial team: how we build these tools</h2>'
            f'<p>Trade Charts is written and maintained by the Trade Charts editorial team, the site\u2019s publisher. We are a reference site, '
            f'not a licensed engineer or contractor, so every number has to come from a published source rather than from opinion.</p>'
            f'<ul><li><b>Sources:</b> NEC (NFPA 70) Chapter 9 and Table 310.16, the 2021 International Fuel Gas Code, manufacturer PT charts and serial-number documents, '
            f'CoolProp/NIST refrigerant data and Miller welding guides. Each page lists the ones it uses.</li>'
            f'<li><b>Method:</b> tables are generated by script from the source data and checked by automated tests before publishing '
            f'(PT charts must match a published chart within 1\u00a0\u00b0F). Values we cannot verify are left out.</li>'
            f'<li><b>Last reviewed:</b> <time datetime="{reviewed}">{human_date(reviewed)}</time>. '
            f'Full method and source list: <a href="{url("/about/")}">About &amp; sources</a>. Found an error? <a href="{url("/contact/")}">Tell us</a>.</li></ul></aside>')


def esc(s):
    return html.escape(str(s), quote=True)

def url(path):
    """site-relative link honoring BASE; path like '/r454b-pt-chart/'"""
    return BASE + path

def abs_url(path):
    return SITE_URL + path

SECTIONS = [
    ('/pt-chart/', 'PT Charts'),
    ('/hvac-calculators/', 'HVAC Calcs'),
    ('/electrical/', 'Electrical'),
    ('/gas-pipe-sizing/', 'Gas Pipe'),
    ('/age-by-serial-number/', 'Age by Serial'),
    ('/welding/', 'Welding'),
    ('/blog/', 'Guides'),
]

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'

def breadcrumb_ld(crumbs):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': abs_url(p)} for i, (n, p) in enumerate(crumbs)]}

def faq_ld(faqs):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in faqs]}

def app_ld(name, desc, path):
    return {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': name, 'description': desc, 'url': abs_url(path),
            'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any (web browser)', 'isAccessibleForFree': True,
            'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}

def org_ld():
    """The site's publisher. Article author and publisher both point to it (no invented person)."""
    return {'@type': 'Organization', '@id': abs_url('/#organization'), 'name': SITE_NAME, 'url': abs_url('/'),
            'logo': {'@type': 'ImageObject', 'url': abs_url('/assets/icon-512.png'), 'width': 512, 'height': 512},
            'email': 'topelitemindset1@gmail.com', 'publishingPrinciples': abs_url('/about/')}

def article_ld(title, desc, path, date_pub=UPDATED):
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': title[:110], 'description': desc, 'url': abs_url(path),
            'datePublished': date_pub, 'dateModified': max(date_pub, UPDATED), 'inLanguage': 'en-US',
            'author': org_ld(), 'publisher': org_ld(),
            'image': abs_url('/assets/og.png'), 'mainEntityOfPage': abs_url(path)}

def faq_html(faqs):
    h = ['<section class="faq" id="faq"><h2>Frequently asked questions</h2>']
    for q, a in faqs:
        h.append(f'<details><summary>{esc(q)}</summary><div class="ans">{a}</div></details>')
    h.append('</section>')
    return '\n'.join(h)

DISCLAIMER = ('<aside class="disclaimer" role="note"><strong>Reference only.</strong> Values are for field reference and training. '
              'Always verify against the equipment manufacturer\u2019s literature and the code edition adopted by your local '
              'authority having jurisdiction (AHJ) before charging, wiring or piping. Work on refrigerant, electrical and gas systems '
              'only if you are qualified and licensed to do so.</aside>')

def nav_html(active):
    items = ''.join(f'<li><a href="{url(p)}"{" aria-current=\"page\"" if active == p else ""}>{esc(n)}</a></li>' for p, n in SECTIONS)
    return items

# Logo mark: a hex nut holding a pressure gauge (safety yellow on charcoal). Used in header, footer and favicon.
MARK_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
            '<path d="M16 1.5 28.6 8.75v14.5L16 30.5 3.4 23.25V8.75z" fill="#ffc20e"/>'
            '<circle cx="16" cy="16" r="10" fill="#161b21"/>'
            '<path d="M9.3 21.2A8 8 0 1 1 22.7 21.2" fill="none" stroke="#ffc20e" stroke-width="1.6" stroke-dasharray="1.4 2.2"/>'
            '<path d="M16 16 21.6 10.4" stroke="#ffc20e" stroke-width="2.4" stroke-linecap="round"/>'
            '<circle cx="16" cy="16" r="2.3" fill="#ffc20e"/></svg>')
# Large outline gauge shown beside the home hero on wide screens (decorative).
HERO_GAUGE = ('<svg class="hero-gauge" viewBox="0 0 200 200" aria-hidden="true" focusable="false">'
              '<path d="M100 8 179.7 54v92L100 192 20.3 146V54z" fill="none" stroke="currentColor" stroke-width="5"/>'
              '<circle cx="100" cy="100" r="62" fill="rgba(0,0,0,.25)" stroke="currentColor" stroke-width="4"/>'
              '<path d="M56.2 143.8A62 62 0 1 1 143.8 143.8" fill="none" stroke="currentColor" stroke-width="10" stroke-dasharray="3 11" opacity=".9"/>'
              '<path d="M125 132A40 40 0 0 0 138 112" fill="none" stroke="#e8590c" stroke-width="10"/>'
              '<path d="M100 100 134 66" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>'
              '<circle cx="100" cy="100" r="10" fill="currentColor"/>'
              '<text x="100" y="152" text-anchor="middle" font-family="ui-monospace,monospace" font-size="15" font-weight="700" fill="currentColor">PSIG</text></svg>')

THEME_BTN = ('<button class="theme-toggle" type="button" aria-pressed="false" aria-label="Dark mode" title="Switch light / dark mode">'
             '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/>'
             '<path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg></button>')
OUTPUT_TAG = '<output class="res" data-out aria-live="polite"></output>'
# Calculate button above every result; Copy / Reset (and Share on PT, superheat, subcooling tools) below it. Shown by app.js.
TOOL_UI = ('<div class="calcbar"><button type="button" class="btn" data-calc>Calculate</button></div>'
           '<output class="res" data-out aria-live="polite" tabindex="-1"></output>'
           '<div class="tbar"><button type="button" data-copy>Copy result</button><button type="button" data-reset>Reset</button>'
           '<button type="button" data-share hidden>Share</button><span class="tmsg" role="status"></span></div>')

# Inline (hashed in the CSP) instead of external files: removes the render-blocking theme.js / site.css requests.
# theme: apply the saved light/dark choice before first paint and mark JS as available (html.js) so tool bars are laid out at first paint.
THEME_JS = ("(function(){var d=document.documentElement;d.className+=' js';try{var t=localStorage.getItem('tc.theme');"
            "if(t==='light'||t==='dark')d.setAttribute('data-theme',t)}catch(e){}})();")
THEME_INLINE = '<script>' + THEME_JS + '</script>'
_CSS = None

def inline_css():
    global _CSS
    if _CSS is None:
        c = open(os.path.join(HERE, 'assets', 'site.css'), encoding='utf-8').read()
        c = re.sub(r'url\((fonts/[^)]+)\)', lambda m: 'url(' + BASE + '/assets/' + m.group(1) + ')', c)
        _CSS = c.strip()
    return _CSS

def csp_hash(text):
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode('utf-8')).digest()).decode() + "'"

def page(path, title, desc, body, crumbs=None, section=None, schema=(), og_type='website', extra_head='', noindex=False, hero='', reviewed=None):
    """Write one HTML page. crumbs: list of (name, path) excluding Home. hero: optional full-width band shown at the top of <main> (home page)."""
    from seo1207 import SEO_DESCS, EXTRA_FAQ
    desc = SEO_DESCS.get(path, desc)
    assert len(desc) <= 160, (path, len(desc))
    title = SEO_TITLES.get(path, title)
    xf = EXTRA_FAQ.get(path)
    if xf and '<section class="faq"' in body:
        i = body.index('<section class="faq"'); j = body.index('</section>', i)
        body = body[:j] + ''.join(f'<details><summary>{esc(q)}</summary><div class="ans">{a}</div></details>' for q, a in xf) + body[j:]
        sch = []
        for s_ in schema:
            if isinstance(s_, dict) and s_.get('@type') == 'FAQPage':
                s_ = dict(s_, mainEntity=list(s_['mainEntity']) + faq_ld(xf)['mainEntity'])
            sch.append(s_)
        schema = sch
    if len(title) > 60 and not noindex:
        LONG_TITLES.append((path, len(title)))
    reviewed = reviewed or UPDATED
    from extra import EXTRA
    from posts2 import related_html
    x = EXTRA.get(path, '') + related_html(path)
    if x:
        body = body.replace('<section class="faq"', x + '<section class="faq"', 1) if '<section class="faq"' in body else (body.replace('</article>', x + '</article>', 1) if '</article>' in body else body + '<section class="more">' + x + '</section>')
    crumbs = crumbs or []
    allc = [('Home', '/')] + crumbs
    schemas = list(schema)
    if crumbs:
        schemas.append(breadcrumb_ld(allc))
    bc = ''
    if crumbs:
        bc = '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + ''.join(
            f'<li><a href="{url(p)}">{esc(n)}</a></li>' if i < len(allc) - 1 else f'<li aria-current="page">{esc(n)}</li>'
            for i, (n, p) in enumerate(allc)) + '</ol></nav>'
    if hero:
        main_open, main_close = f'<main id="main" class="has-hero">\n{hero}\n<div class="wrap">', '</div>\n</main>'
    else:
        main_open, main_close = '<main id="main" class="wrap">', '</main>'
    gsv = f'<meta name="google-site-verification" content="{esc(GSV)}">' if (GSV and path == '/') else ''
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    csp = (f"default-src 'self'; script-src 'self' {csp_hash(THEME_JS)}; style-src 'self' {csp_hash(inline_css())}; img-src 'self' data:; font-src 'self'; connect-src 'self'; "
           "object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")
    head = f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
{gsv}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{abs_url(path)}">
{'' if noindex else f'<link rel="alternate" hreflang="en-us" href="{abs_url(path)}">' + chr(10) + f'<link rel="alternate" hreflang="x-default" href="{abs_url(path)}">' + chr(10)}<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{abs_url(path)}">
<meta property="og:image" content="{abs_url('/assets/og.png')}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1c232a">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{url('/favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{url('/assets/icon-180.png')}">
<link rel="manifest" href="{url('/site.webmanifest')}">
{THEME_INLINE}
<link rel="preload" href="{url('/assets/fonts/barlow-condensed-bold.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{url('/assets/fonts/barlow-condensed-semibold.woff2')}" as="font" type="font/woff2" crossorigin>
<style>{inline_css()}</style>
<script src="{url('/assets/app.js')}?v={ASSET_V}" defer></script>
{extra_head}
{''.join(ld(s) for s in schemas)}
</head>
<body data-base="{BASE}">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
 <div class="wrap top-in">
  <a class="brand" href="{url('/')}" aria-label="{SITE_NAME} home"><span class="mark">{MARK_SVG}</span><span>Trade<b>Charts</b></span></a>
  <button class="navbtn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
  {THEME_BTN}
  <nav id="nav" class="nav" aria-label="Main"><ul>{nav_html(section)}</ul></nav>
  <form class="search" role="search" action="{url('/search/')}" method="get"><label class="sr" for="q">Search charts</label><input id="q" name="q" type="search" placeholder="Search: r454b, 3/4 emt, 10 awg\u2026" autocomplete="off"><div class="sres" hidden></div></form>
 </div>
</header>
{main_open}
{bc}
{body}
{DISCLAIMER}
{'' if noindex else editorial_html(reviewed)}
{main_close}
<footer class="foot">
 <div class="wrap foot-in">
  <div><strong class="fbrand"><span class="mark">{MARK_SVG}</span><span>Trade<b>Charts</b></span></strong><p>Free, fast field reference for US HVAC, refrigeration, electrical, plumbing and welding trades. No sign-up, no tracking.</p></div>
  <ul><li><a href="{url('/pt-chart/')}">Refrigerant PT charts</a></li><li><a href="{url('/superheat-calculator/')}">Superheat calculator</a></li><li><a href="{url('/conduit-fill-calculator/')}">Conduit fill calculator</a></li><li><a href="{url('/gas-pipe-sizing/')}">Gas pipe sizing</a></li><li><a href="{url('/age-by-serial-number/')}">Age by serial number</a></li></ul>
  <ul><li><a href="{url('/about/')}">About &amp; sources</a></li><li><a href="{url('/contact/')}">Contact</a></li><li><a href="{url('/privacy/')}">Privacy</a></li><li><a href="{url('/terms/')}">Terms</a></li><li><a href="{url('/sitemap.xml')}">Sitemap</a></li></ul>
 </div>
 <p class="wrap fine">&copy; 2026 {SITE_NAME}. Reference only &mdash; verify with code and manufacturer data. Not affiliated with any manufacturer, NFPA or ICC; trademarks belong to their owners.</p>
</footer>
</body>
</html>
'''
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    head = head.replace(OUTPUT_TAG, TOOL_UI)
    PAGES.append(dict(path=path, title=title, desc=desc, section=section, words=words, noindex=noindex))
    fn = os.path.join(OUT, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(OUT, path.strip('/'))
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(head)

def table(headers, rows, cls='data', caption=None):
    h = [f'<div class="tblwrap"><table class="{cls}">']
    if caption:
        h.append(f'<caption>{caption}</caption>')
    h.append('<thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in headers) + '</tr></thead><tbody>')
    for r in rows:
        h.append('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r)) + '</tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)

def links(items):
    return '<ul class="linkgrid">' + ''.join(f'<li><a href="{url(p)}">{esc(n)}</a></li>' for p, n in items) + '</ul>'

def fmt(x, nd=1):
    if x is None:
        return '\u2014'
    return f'{x:,.{nd}f}'
