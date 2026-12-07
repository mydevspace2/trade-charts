"""Search Console query pass (2026-12-07).
Queries with impressions (GSC 28 days to 2026-12-05) mapped to pages:
- title/meta overrides and extra FAQ for pages Google already shows (ampacity table / NEC 310.16, 407a/410a/438a/448a pt chart,
  subcooling calculator, voltage drop calculator, box fill chart);
- new pages for queries without a dedicated page: voltage drop chart, aluminum wire ampacity, wire size chart (hub for the
  wire-size-for-N-amp posts), R-410A standing pressure, R-410A superheat chart.
Every number is computed from the verified data already in data/ (NEC 310.16, Chapter 9 Table 8, PT data checked by test_data.py).
"""
import json, os
from core import *

E = json.load(open(os.path.join(HERE, 'data', 'electrical.json')))

# ---------------------------------------------------------------- overrides for existing pages
SEO_TITLE_OVR = {
    '/wire-ampacity-chart/': 'NEC Ampacity Table 310.16: Wire Ampacity Chart (Cu/Al)',
    '/r407a-pt-chart/': 'R-407A PT Chart: 407A P-T Chart in \u00b0F & \u00b0C',
    '/r410a-pt-chart/': 'R-410A PT Chart: 410A Pressure Temperature Chart',
    '/r438a-pt-chart/': 'R-438A PT Chart: 438A (MO99) Pressure-Temp Chart',
    '/r448a-pt-chart/': 'R-448A PT Chart: 448A Pressure-Temperature Chart',
    '/subcooling-calculator/': 'Subcooling Calculator & Subcooling Calculation (\u00b0F/\u00b0C)',
    '/voltage-drop-calculator/': 'Voltage Drop Calculator: 120V, 240V & 3-Phase (NEC)',
    '/box-fill-calculator/': 'Box Fill Calculator & NEC Box Fill Chart (314.16)',
}
SEO_TITLES.update(SEO_TITLE_OVR)

SEO_DESCS = {
    '/wire-ampacity-chart/': 'NEC Table 310.16 ampacity table for copper and aluminum wire, 14 AWG to 1000 kcmil at 60/75/90 \u00b0C, with a lookup and the rules for picking a column.',
    '/r407a-pt-chart/': 'R-407A PT chart (407A P-T chart): bubble and dew pressure for every temperature in \u00b0F and \u00b0C, checked against published charts, with a lookup.',
    '/r410a-pt-chart/': 'R-410A PT chart: 410A pressure temperature chart in psig for every \u00b0F and \u00b0C, with a lookup, standing pressure and superheat examples.',
    '/r438a-pt-chart/': 'R-438A (MO99) PT chart: 438A bubble and dew pressures by temperature from the Chemours chart, with a lookup for superheat and subcooling.',
    '/subcooling-calculator/': 'Free subcooling calculator: liquid line pressure and temperature to subcooling for R-410A, R-454B, R-32 and 29 more, with the subcooling calculation shown.',
    '/voltage-drop-calculator/': 'Voltage drop calculator for 120 V, 240 V and three-phase circuits using NEC Table 8 resistance. Shows % drop and the smallest wire size under 3%.',
}

EXTRA_FAQ = {
    '/wire-ampacity-chart/': [
        ('What is the ampacity of 350 kcmil copper?', 'NEC Table 310.16 gives 350 kcmil copper 260 A at 60 \u00b0C, 310 A at 75 \u00b0C and 350 A at 90 \u00b0C; 350 kcmil aluminum is 210, 250 and 280 A.'),
        ('What is the ampacity of 750 kcmil copper?', '400 A at 60 \u00b0C, 475 A at 75 \u00b0C and 535 A at 90 \u00b0C in Table 310.16. Aluminum 750 kcmil is 320, 385 and 435 A.'),
        ('Is THHN ampacity the 90 \u00b0C column?', 'THHN insulation is rated 90 \u00b0C, so its table value is the 90 \u00b0C column (for example 30 A for 12 AWG copper). The usable ampacity is still limited by the terminal rating, usually 60 \u00b0C or 75 \u00b0C, and by 240.4(D) for 14\u201310 AWG.'),
    ],
    '/subcooling-calculator/': [
        ('How do you do a subcooling calculation?', 'Read the liquid-line pressure, convert it to the saturated (bubble) temperature on the PT chart, then subtract the liquid-line temperature: subcooling = saturated condensing temperature \u2212 liquid line temperature. Example R-410A: 365 psig is about 110 \u00b0F saturated; a 100 \u00b0F line gives 10 \u00b0F subcooling.'),
    ],
    '/voltage-drop-calculator/': [
        ('How do I calculate voltage drop on a 240 V circuit?', 'Use the single-phase formula VD = 2 \u00d7 L \u00d7 R \u00d7 I \u00f7 1000 and divide by 240 for the percentage. The same wire and load drop the same number of volts at 120 V and 240 V, so the percentage at 240 V is half.'),
        ('Is there a voltage drop chart?', f'Yes: the <a href="{url("/voltage-drop-chart/")}">voltage drop chart</a> lists the longest one-way run that stays under 3% for each wire size and load at 120 V and 240 V.'),
    ],
    '/box-fill-calculator/': [
        ('What is the NEC box fill chart?', 'NEC Table 314.16(A) lists the volume and maximum number of same-size conductors for standard metal boxes, and Table 314.16(B) gives the volume per conductor (2.00 in\u00b3 for 14 AWG, 2.25 for 12 AWG, 2.50 for 10 AWG, 3.00 for 8 AWG, 5.00 for 6 AWG). Both are on this page.'),
    ],
    '/r410a-pt-chart/': [
        ('What is the standing pressure of R-410A at 70 \u00b0F?', f'About 202 psig, the saturation pressure at 70 \u00b0F. See the <a href="{url("/r410a-standing-pressure-chart/")}">R-410A standing pressure chart</a> for other outdoor temperatures.'),
    ],
}

# ---------------------------------------------------------------- helpers
SZ = ['14', '12', '10', '8', '6', '4', '3', '2', '1', '1/0', '2/0', '3/0', '4/0', '250', '300', '350', '400', '500', '600', '700', '750', '800', '900', '1000']
LIM = {('cu', '14'): 15, ('cu', '12'): 20, ('cu', '10'): 30, ('al', '12'): 15, ('al', '10'): 25}  # NEC 240.4(D)

def awg(s):
    return f'{s} kcmil' if s.isdigit() and int(s) >= 250 else f'{s} AWG'

def usable(m, s, col):
    a = E['ampacity'][s][m]
    if not a:
        return None
    v = a[col]
    return min(v, LIM[(m, s)]) if (m, s) in LIM else v

def min_size(m, amps, col):
    for s in SZ:
        u = usable(m, s, col)
        if u is not None and u >= amps:
            return s
    return None

def gnd(amps):  # NEC Table 250.122 rows used for these breaker sizes (copper, aluminum)
    if amps <= 15: return ('14', '12')
    if amps <= 20: return ('12', '10')
    if amps <= 60: return ('10', '8')
    if amps <= 100: return ('8', '6')
    return ('6', '4')

def maxlen(m, s, amps, volts, pct=3.0):
    r = E['t8'][s][m]
    return pct / 100 * volts * 1000 / (2 * r * amps)

def L(p, t):
    return f'<a href="{url(p)}">{t}</a>'

VD_TOOL = lambda: f'''<section class="tool"><h2>Voltage drop calculator</h2><div class="calc" data-tool="vd"><div class="row">
<label>Material <select data-m><option value="cu">Copper</option><option value="al">Aluminum</option></select></label>
<label>Size <select data-s>{''.join(f'<option value="{s}"{" selected" if s == "12" else ""}>{awg(s)}</option>' for s in E['t8'] if s not in ('18', '16'))}</select></label>
<label>Phase <select data-ph><option value="1">Single-phase / DC</option><option value="3">Three-phase</option></select></label></div><div class="row">
<label>One-way length (ft) <input type="number" inputmode="decimal" data-l value="75"></label>
<label>Current (A) <input type="number" inputmode="decimal" data-i value="16"></label>
<label>Voltage (V) <input type="number" inputmode="decimal" data-v value="120"></label></div>
<output class="res" data-out aria-live="polite"></output></div></section>'''

SRC310 = 'NEC (NFPA 70) 2023 Table 310.16, as printed in NFPA TIA 1691'


# ---------------------------------------------------------------- 1. voltage drop chart
def vd_chart():
    path = '/voltage-drop-chart/'
    loads = [15, 20, 30, 40, 50, 60, 80, 100, 125, 150, 200]
    sizes = ['14', '12', '10', '8', '6', '4', '3', '2', '1/0', '2/0', '4/0']
    def grid(m, volts):
        rows = []
        for a in loads:
            cells = [f'{a} A']
            for s in sizes:
                u = usable(m, s, 1)
                if E['t8'][s][m] is None or u is None:
                    cells.append('\u2014'); continue
                if u < a:
                    cells.append('<span class="muted">\u2014</span>'); continue
                cells.append(f'{maxlen(m, s, a, volts):.0f}')
            rows.append(cells)
        return table(['Load'] + [awg(s).replace(' AWG', '') for s in sizes], rows, cls='data chart')
    per = [(awg(s), f"{E['t8'][s]['cu']}", f"{2 * 100 * E['t8'][s]['cu'] / 1000:.3f}", (f"{E['t8'][s]['al']}" if E['t8'][s]['al'] else '\u2014'),
            (f"{2 * 100 * E['t8'][s]['al'] / 1000:.3f}" if E['t8'][s]['al'] else '\u2014')) for s in ['14', '12', '10', '8', '6', '4', '3', '2', '1', '1/0', '2/0', '3/0', '4/0', '250', '300', '350', '500']]
    r12 = E['t8']['12']['cu']; r10 = E['t8']['10']['cu']
    ex1 = maxlen('cu', '12', 16, 120); ex2 = maxlen('cu', '12', 16, 240)
    faqs = [('How far can you run 12 AWG wire on a 20 amp circuit?', f'At 3% drop and a 16 A load (80% of 20 A), 12 AWG copper reaches about {ex1:.0f} ft one way on 120 V and {ex2:.0f} ft on 240 V, using NEC Table 8 resistance ({r12} \u03a9 per 1,000 ft). At the full 20 A the limits are {maxlen("cu", "12", 20, 120):.0f} ft and {maxlen("cu", "12", 20, 240):.0f} ft.'),
            ('What is an acceptable voltage drop?', 'NEC informational notes to 210.19(A) and 215.2(A) recommend no more than 3% on a branch circuit or feeder and 5% total. They are recommendations, not enforceable rules, unless another section or the equipment instructions require it.'),
            ('Why does 240 V allow twice the distance of 120 V?', 'The same current through the same wire drops the same number of volts, but 3% of 240 V is 7.2 V instead of 3.6 V. For the same load in amps, the allowed length doubles.'),
            ('Is this voltage drop chart for three-phase?', 'No. The chart uses the single-phase formula (2 \u00d7 L). For a balanced three-phase circuit multiply the lengths by 2 \u00f7 1.732 = 1.155, or use the calculator above with Phase set to three-phase.'),
            ('Why are some cells blank?', 'A dash means the wire is too small for that load at its 75 \u00b0C ampacity (or the 240.4(D) limit for 14\u201310 AWG). Voltage drop never allows a wire smaller than its ampacity permits.')]
    body = f'''<article><h1>Voltage Drop Chart: Maximum Wire Length at 3%</h1>
<p class="lead">How long can a run be before voltage drop passes 3%? The tables below give the <b>maximum one-way distance in feet</b> for each wire size and load at 120 V and 240 V single-phase, calculated from NEC Chapter 9 Table 8 conductor resistance. Use the calculator for any other length, load or voltage.</p>
{VD_TOOL()}
<h2>120 V voltage drop chart: copper, 3% (max one-way feet)</h2>
{grid('cu', 120)}
<p>Columns are wire sizes (AWG). A dash means the wire is too small for the load at its 75 \u00b0C ampacity, or above the NEC 240.4(D) limit for 14, 12 and 10 AWG.</p>
<h2>240 V voltage drop chart: copper, 3% (max one-way feet)</h2>
{grid('cu', 240)}
<h2>240 V voltage drop chart: aluminum, 3% (max one-way feet)</h2>
{grid('al', 240)}
<h2>Voltage drop calculation table: volts per amp per 100 ft</h2>
<p>For a quick calculation by hand, multiply the value below by the load in amps and by the one-way length in hundreds of feet. The result is the drop in volts for a single-phase (two-wire) circuit.</p>
{table(['Size', 'Cu \u03a9/kft', 'Cu V per A per 100 ft', 'Al \u03a9/kft', 'Al V per A per 100 ft'], per, cls='data chart')}
<h2>Worked example: 240 V well pump, 150 ft</h2>
<p>A 240 V load draws 16 A at the end of a 150 ft one-way run. 12 AWG copper: 0.396 V per amp per 100 ft \u00d7 16 A \u00d7 1.5 = {0.396 * 16 * 1.5:.2f} V, which is {0.396 * 16 * 1.5 / 240 * 100:.1f}% of 240 V. That is within 3%, and the 240 V chart confirms it: 12 AWG at 15\u201320 A reaches about {maxlen("cu", "12", 20, 240):.0f}\u2013{maxlen("cu", "12", 15, 240):.0f} ft. At 120 V the same run would drop {0.396 * 16 * 1.5 / 120 * 100:.1f}% and you would move up to 10 AWG ({2 * 100 * r10 / 1000:.3f} V per A per 100 ft: {2 * 100 * r10 / 1000 * 16 * 1.5 / 120 * 100:.1f}%).</p>
<h2>How the chart is calculated</h2>
<p class="formula">Max length (ft) = 3% \u00d7 V \u00d7 1000 \u00f7 (2 \u00d7 R \u00d7 I)</p>
<p>R is the NEC Chapter 9 Table 8 DC resistance of stranded uncoated copper or aluminum at 75 \u00b0C, in ohms per 1,000 ft; I is the load current and V the circuit voltage. Table 8 resistance is close to AC impedance for small conductors. For 1/0 and larger in steel raceway, Table 9 effective impedance gives a slightly higher drop, so treat the large-size cells as an upper limit. Size the conductor for ampacity first ({L('/wire-size-chart/', 'wire size chart')}, {L('/wire-ampacity-chart/', 'ampacity table')}), then check voltage drop and upsize if needed. Background: {L('/blog/voltage-drop-3-percent-rule/', 'the 3% voltage drop rule')}.</p>
{links([('/voltage-drop-calculator/', 'Voltage drop calculator'), ('/wire-size-chart/', 'Wire size chart by amps'), ('/wire-ampacity-chart/', 'NEC ampacity table'), ('/aluminum-wire-ampacity-chart/', 'Aluminum wire ampacity'), ('/blog/detached-garage-subpanel-wire-size/', 'Detached garage subpanel example')])}
<p class="src">Source: NEC (NFPA 70) Chapter 9 Table 8 (conductor properties, DC resistance at 75 \u00b0C) and {SRC310} for the ampacity limits. Calculated values; confirm with the code edition adopted locally.</p>
{faq_html(faqs)}
</article>'''
    title = 'Voltage Drop Chart: Max Wire Length at 120V & 240V'
    desc = 'Voltage drop chart: maximum one-way distance for 14 AWG to 4/0 copper and aluminum at 120 V and 240 V (3% drop, NEC Table 8), plus a calculator.'
    page(path, title, desc, body, crumbs=[('Electrical', '/electrical/'), ('Voltage drop chart', path)], section='/electrical/',
         schema=[app_ld('Voltage drop calculator', desc, path), article_ld(title, desc, path, '2026-12-07'), faq_ld(faqs)], reviewed='2026-12-07')


# ---------------------------------------------------------------- 2. aluminum wire ampacity
def al_chart():
    path = '/aluminum-wire-ampacity-chart/'
    rows = []
    for s in SZ:
        a = E['ampacity'][s]['al']
        if not a:
            continue
        rows.append((awg(s), f'{a[0]} A', f'{a[1]} A', f'{a[2]} A', f"{E['t8'][s]['al']}" if E['t8'][s]['al'] else '\u2014'))
    eq = []
    for s in ['12', '10', '8', '6', '4', '3', '2', '1', '1/0', '2/0', '3/0', '4/0', '250', '300', '350', '500']:
        cu75 = usable('cu', s, 1)
        al = min_size('al', cu75, 1)
        eq.append((awg(s) + ' Cu', f'{cu75} A', awg(al) + ' Al' if al else '\u2014', f'{usable("al", al, 1)} A' if al else '\u2014'))
    faqs = [('What is the ampacity of aluminum wire?', 'NEC Table 310.16 lists aluminum and copper-clad aluminum from 12 AWG to 2000 kcmil. Common sizes at 75 \u00b0C: 6 AWG 50 A, 4 AWG 65 A, 2 AWG 90 A, 1/0 AWG 120 A, 2/0 135 A, 4/0 180 A, 250 kcmil 205 A, 350 kcmil 250 A.'),
            ('What size aluminum wire for 100 amps?', 'At the 75 \u00b0C column, 1 AWG aluminum is rated exactly 100 A. On 60 \u00b0C terminals use 1/0 AWG aluminum (100 A). Dwelling services and main feeders may instead be sized with NEC 310.12, which is not covered by this chart.'),
            ('Is aluminum wire one size bigger than copper?', 'Roughly one to two sizes. Aluminum has about 61% of copper\u2019s conductivity, so for the same ampacity it needs a larger cross-section; the equivalence table above lists the exact matches from Table 310.16.'),
            ('Why is there no 14 AWG aluminum?', 'Table 310.16 starts aluminum and copper-clad aluminum at 12 AWG, and NEC 240.4(D) limits 12 AWG aluminum to 15 A and 10 AWG aluminum to 25 A overcurrent protection.'),
            ('Can aluminum wire go on any breaker?', 'Only on terminals identified for aluminum (marked AL/CU or CO/ALR for 15\u201320 A devices). Use the torque values on the equipment label and an antioxidant compound where the manufacturer calls for it.')]
    body = f'''<article><h1>Aluminum Wire Ampacity Chart (NEC 310.16)</h1>
<p class="lead">Allowable ampacity of aluminum and copper-clad aluminum conductors from NEC Table 310.16 at 60, 75 and 90 \u00b0C, for not more than three current-carrying conductors at 30 \u00b0C (86 \u00b0F) ambient. Below the chart: the aluminum size that matches each copper size, and the resistance you need for voltage drop.</p>
<section class="tool"><h2>Aluminum ampacity lookup</h2><div class="calc" data-tool="amp"><div class="row">
<label>Size <select data-s>{''.join(f'<option value="{s}"{" selected" if s == "2" else ""}>{awg(s)}</option>' for s in SZ if E['ampacity'][s]['al'])}</select></label>
<label>Material <select data-m><option value="al" selected>Aluminum</option><option value="cu">Copper</option></select></label>
<label>Column <select data-c><option value="0">60 \u00b0C</option><option value="1" selected>75 \u00b0C</option><option value="2">90 \u00b0C</option></select></label></div>
<output class="res" data-out aria-live="polite"></output></div></section>
<h2>Aluminum wire ampacity table (NEC 310.16)</h2>
{table(['Size', 'Al 60 \u00b0C (TW, UF)', 'Al 75 \u00b0C (THW, THWN, XHHW, USE)', 'Al 90 \u00b0C (THHN, XHHW-2, USE-2)', 'Resistance \u03a9/kft (Table 8)'], rows, cls='data chart')}
<p>NEC 240.4(D) limits overcurrent protection of 12 AWG aluminum to 15 A and 10 AWG aluminum to 25 A, whatever the table says.</p>
<h2>Copper to aluminum: equivalent sizes at 75 \u00b0C</h2>
<p>The smallest aluminum conductor whose 75 \u00b0C ampacity is at least the copper conductor\u2019s 75 \u00b0C ampacity (after the 240.4(D) limits):</p>
{table(['Copper size', 'Cu 75 \u00b0C', 'Aluminum equal or better', 'Al 75 \u00b0C'], eq)}
<p>Matching ampacity does not match voltage drop exactly: aluminum has higher resistance per circular mil, so check long runs with the {L('/voltage-drop-chart/', 'voltage drop chart')}.</p>
<h2>Where aluminum is used</h2>
<p>Aluminum conductors are common for service entrance cable (SE/SER), feeders to subpanels, mobile home and RV feeders, and large commercial feeders, where the weight and cost savings are large. Branch circuits to devices are usually copper. Terminals must be identified for aluminum, and the termination temperature rule of NEC 110.14(C) applies exactly as for copper: circuits of 100 A or less, or 14 through 1 AWG conductors, use the 60 \u00b0C column unless the equipment is listed and marked for 75 \u00b0C.</p>
<h2>Example: 60 A subpanel feeder in aluminum</h2>
<p>With 75 \u00b0C terminals on both ends, 4 AWG aluminum is rated {usable("al", "4", 1)} A in the 75 \u00b0C column, which covers a 60 A breaker. If any termination is only 60 \u00b0C, 4 AWG aluminum drops to {usable("al", "4", 0)} A and you need 3 AWG ({usable("al", "3", 0)} A) or larger. More cases in {L('/blog/detached-garage-subpanel-wire-size/', 'sizing wire for a detached garage subpanel')} and the {L('/wire-size-chart/', 'wire size chart by amps')}.</p>
{links([('/wire-ampacity-chart/', 'NEC ampacity table (Cu & Al)'), ('/wire-size-chart/', 'Wire size chart by amps'), ('/voltage-drop-chart/', 'Voltage drop chart'), ('/2-awg-wire-ampacity/', '2 AWG ampacity'), ('/4-0-awg-wire-ampacity/', '4/0 AWG ampacity'), ('/blog/60c-75c-90c-ampacity-columns-explained/', '60/75/90 \u00b0C columns explained')])}
<p class="src">Source: {SRC310} (aluminum or copper-clad aluminum columns); NEC Chapter 9 Table 8 for resistance; NEC 240.4(D) and 110.14(C). Confirm the edition adopted in your jurisdiction.</p>
{faq_html(faqs)}
</article>'''
    title = 'Aluminum Wire Ampacity Chart (NEC 310.16, 60/75/90\u00b0C)'
    desc = 'Aluminum wire ampacity chart from NEC Table 310.16: 12 AWG to 1000 kcmil at 60, 75 and 90 \u00b0C, copper-to-aluminum equivalents and resistance.'
    page(path, title, desc, body, crumbs=[('Electrical', '/electrical/'), ('Ampacity chart', '/wire-ampacity-chart/'), ('Aluminum ampacity', path)], section='/electrical/',
         schema=[app_ld('Aluminum ampacity lookup', desc, path), article_ld(title, desc, path, '2026-12-07'), faq_ld(faqs)], reviewed='2026-12-07')


# ---------------------------------------------------------------- 3. wire size chart (hub for the wire-size posts)
POSTS_WS = {50: '/blog/wire-size-for-50-amp-breaker/', 60: '/blog/wire-size-for-60-amp-breaker/', 70: '/blog/wire-size-for-70-amp-breaker/',
            80: '/blog/wire-size-for-80-amp-breaker/', 90: '/blog/wire-size-for-90-amp-breaker/'}

def wire_size_chart():
    path = '/wire-size-chart/'
    amps = [15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100, 110, 125, 150, 175, 200]
    rows = []
    for a in amps:
        c60 = min_size('cu', a, 0) if a <= 100 else None
        a60 = min_size('al', a, 0) if a <= 100 else None
        c75, a75 = min_size('cu', a, 1), min_size('al', a, 1)
        g = gnd(a)
        lab = f'<a href="{url(POSTS_WS[a])}">{a} A</a>' if a in POSTS_WS else f'{a} A'
        rows.append((lab, awg(c60) if c60 else 'use 75 \u00b0C', awg(c75), awg(a60) if a60 else 'use 75 \u00b0C', awg(a75), f'{g[0]} Cu / {g[1]} Al'))
    faqs = [('What size wire for 30 amps?', '10 AWG copper. NEC 240.4(D) allows 10 AWG copper on a 30 A breaker; in aluminum use 8 AWG (35 A at 60 \u00b0C), because 10 AWG aluminum is limited to 25 A.'),
            ('What size wire for 40 amps?', '8 AWG copper (40 A at 60 \u00b0C, 50 A at 75 \u00b0C). In aluminum, 8 AWG reaches 40 A only at 75 \u00b0C; on 60 \u00b0C terminals use 6 AWG aluminum (40 A).'),
            ('What size wire for 100 amps?', 'On 60 \u00b0C terminals 1 AWG copper (110 A) or 1/0 AWG aluminum (100 A); with 75 \u00b0C terminals 3 AWG copper (100 A) or 1 AWG aluminum (100 A). A dwelling service or main feeder may be sized with NEC 310.12 instead.'),
            ('What size wire for 200 amps?', 'At 75 \u00b0C, 3/0 AWG copper (200 A) or 250 kcmil aluminum (205 A) from Table 310.16. For a dwelling service or main feeder NEC 310.12 permits smaller conductors, which this table does not show.'),
            ('Which column should I use, 60 \u00b0C or 75 \u00b0C?', 'NEC 110.14(C)(1)(a): circuits rated 100 A or less, or 14\u20131 AWG conductors, use 60 \u00b0C unless every termination is listed and marked for 75 \u00b0C. Above 100 A, 75 \u00b0C terminations are the norm. NM cable is always limited to the 60 \u00b0C ampacity (334.80).')]
    body = f'''<article><h1>Wire Size Chart by Amps (NEC 310.16)</h1>
<p class="lead">The smallest copper and aluminum wire for each breaker size from 15 to 200 amps, from NEC Table 310.16 with the 240.4(D) small-conductor limits applied, plus the minimum equipment grounding conductor from Table 250.122. Ordinary conditions: up to three current-carrying conductors, 30 \u00b0C ambient.</p>
<h2>Wire size chart: breaker amps to minimum wire size</h2>
{table(['Breaker', 'Copper 60 \u00b0C', 'Copper 75 \u00b0C', 'Aluminum 60 \u00b0C', 'Aluminum 75 \u00b0C', 'Ground (250.122)'], rows, cls='data chart')}
<p>\u201cUse 75 \u00b0C\u201d: above 100 A the 60 \u00b0C column does not normally apply (110.14(C)(1)(b)). Linked amperages open a full worked guide for that breaker size.</p>
<h2>How to read the chart</h2>
<ol><li><b>Find the termination rating.</b> Look at the breaker and the equipment lugs. If either is 60 \u00b0C, or the wire is NM (Romex) cable, use the 60 \u00b0C column.</li>
<li><b>Pick the material.</b> Aluminum needs a larger size for the same current; terminals must be marked for aluminum.</li>
<li><b>Apply corrections.</b> Continuous loads need 125% (for example a 40 A continuous EV charger needs a 50 A circuit). Hot attics, rooftops and more than three current-carrying conductors in one raceway reduce ampacity (310.15(B) and (C)(1)); see {L('/blog/ampacity-derating-bundled-conductors/', 'ampacity derating')}.</li>
<li><b>Check voltage drop.</b> Long runs may need a bigger wire than ampacity alone: use the {L('/voltage-drop-chart/', 'voltage drop chart')}.</li></ol>
<h2>Example: 50 A range circuit, 60 ft</h2>
<p>A 50 A breaker with 75 \u00b0C terminals and individual THHN conductors in conduit: the 75 \u00b0C column gives 8 AWG copper (50 A). The same circuit in NM cable is limited to the 60 \u00b0C column, so 6 AWG copper (55 A). The ground is 10 AWG copper from Table 250.122. At 60 ft one way on 240 V, 6 AWG copper drops well under 3% at 40 A. Full details: {L('/blog/wire-size-for-50-amp-breaker/', 'wire size for a 50 amp breaker')}.</p>
<h2>Small conductors: the 15/20/30 A rule</h2>
<p>NEC 240.4(D) caps the breaker on 14 AWG copper at 15 A, 12 AWG copper at 20 A and 10 AWG copper at 30 A (12 AWG aluminum 15 A, 10 AWG aluminum 25 A), even though Table 310.16 lists higher values. Exceptions exist for motor circuits, air-conditioning equipment with a nameplate maximum breaker size, and some control circuits (240.4(G)); follow the equipment nameplate in those cases.</p>
<h2>Guides by breaker size</h2>
{links([(p, f'Wire size for a {a} amp breaker') for a, p in POSTS_WS.items()] + [('/blog/detached-garage-subpanel-wire-size/', 'Detached garage subpanel wire size'), ('/blog/60c-75c-90c-ampacity-columns-explained/', '60/75/90 \u00b0C columns explained')])}
<h2>Related charts</h2>
{links([('/wire-ampacity-chart/', 'NEC ampacity table 310.16'), ('/aluminum-wire-ampacity-chart/', 'Aluminum wire ampacity chart'), ('/voltage-drop-chart/', 'Voltage drop chart'), ('/conduit-fill-calculator/', 'Conduit fill calculator'), ('/10-awg-wire-ampacity/', '10 AWG ampacity'), ('/6-awg-wire-ampacity/', '6 AWG ampacity')])}
<p class="src">Sources: {SRC310}; NEC 240.4(D) small-conductor limits; NEC 110.14(C) termination temperature; NEC Table 250.122 equipment grounding conductors. Confirm the edition adopted in your jurisdiction.</p>
{faq_html(faqs)}
</article>'''
    title = 'Wire Size Chart by Amps: Copper & Aluminum (NEC 310.16)'
    desc = 'Wire size chart by amps: minimum copper and aluminum wire for 15 to 200 A breakers at 60 and 75 \u00b0C (NEC 310.16 and 240.4(D)) plus ground size.'
    page(path, title, desc, body, crumbs=[('Electrical', '/electrical/'), ('Wire size chart', path)], section='/electrical/',
         schema=[article_ld(title, desc, path, '2026-12-07'), faq_ld(faqs)], reviewed='2026-12-07')


# ---------------------------------------------------------------- 4/5. R-410A standing pressure and superheat chart
def hvac_new():
    import pages_hvac as H
    r = H.BY['r410a']
    path = '/r410a-standing-pressure-chart/'
    others = [H.BY[x] for x in ('r454b', 'r32', 'r22')]
    rows = []
    for F in range(40, 111, 2):
        rows.append([f'{F} \u00b0F ({H.c_of(F):.1f} \u00b0C)', H.ps(H.pf(r, F, 0))] + [H.ps(H.pf(o, F, 0)) for o in others])
    p70 = H.pf(r, 70, 0); p80 = H.pf(r, 80, 0); p90 = H.pf(r, 90, 0); p60 = H.pf(r, 60, 0)
    faqs = [('What should R-410A standing pressure be?', f'Equal to the saturation pressure at the temperature of the equipment: about {p60:.0f} psig at 60 \u00b0F, {p70:.0f} psig at 70 \u00b0F, {p80:.0f} psig at 80 \u00b0F and {p90:.0f} psig at 90 \u00b0F, once the system has been off long enough for pressures and temperatures to equalize.'),
            ('What are R-410A pressures on a 70 degree day?', f'With the unit off and equalized, about {p70:.0f} psig on both gauges. With the unit running, pressures depend on load, airflow and charge, so convert them to saturation temperatures with the PT chart and judge superheat and subcooling instead.'),
            ('Does standing pressure tell me the charge?', 'No. Any amount of liquid in the system gives the same saturation pressure. A reading well below the chart value suggests the system is nearly empty (vapor only); a reading above it can mean non-condensables or a different refrigerant.'),
            ('Why is my standing pressure higher than the chart?', 'Usually the equipment is warmer than the air you measured (sun on the condenser), the unit has not equalized, or there is air or nitrogen in the system. See non-condensables and high standing pressure.')]
    body = f'''<article><h1>R-410A Standing Pressure Chart</h1>
<p class="lead">When an R-410A system is off and has equalized, the pressure on both gauges is the <b>saturation pressure at the equipment temperature</b>. At 70 \u00b0F that is about <b>{p70:.0f} psig</b>; at 80 \u00b0F about {p80:.0f} psig. The chart lists R-410A standing pressure from 40 to 110 \u00b0F, with R-454B, R-32 and R-22 for comparison.</p>
{H.pt_tool(r, compact=True)}
<h2>R-410A standing pressure by temperature (psig)</h2>
{table(['Equipment / outdoor temp', 'R-410A', 'R-454B', 'R-32', 'R-22'], rows, cls='data chart')}
<p>Values are bubble-point (liquid) pressures, which is what a system holding liquid shows at rest. R-410A and R-32 have almost no glide; for R-454B the dew pressure is slightly lower (see its {L('/r454b-pt-chart/', 'PT chart')}).</p>
<h2>How to take a standing pressure reading</h2>
<ol><li>Turn the system off and wait until the pressures equalize and the equipment reaches ambient temperature; in direct sun, the condenser can be several degrees warmer than the shade.</li>
<li>Measure the temperature of the equipment or line set itself, not the weather report.</li>
<li>Read the pressure and compare it with the chart. Within a few psi is normal; gauge accuracy and temperature differences explain small gaps.</li></ol>
<h2>What a reading tells you</h2>
<ul><li><b>Matches the chart:</b> there is liquid refrigerant in the system and it is probably R-410A. It does not tell you whether the charge is correct.</li>
<li><b>Well below the chart:</b> the system may be nearly empty (only vapor left), or the refrigerant is not R-410A.</li>
<li><b>Above the chart:</b> check that the temperature is right; if it is, non-condensables (air, nitrogen) or mixed refrigerant are likely. See {L('/blog/non-condensables-high-standing-pressure/', 'non-condensables and high standing pressure')}.</li></ul>
<h2>Example: 70 \u00b0F day</h2>
<p>A heat pump has been off all morning; the line set reads 70 \u00b0F. The chart gives {p70:.1f} psig. The gauges show 203 psig: within about 1 psi, normal. If they showed 230 psig at the same temperature, the pressure would match a saturation temperature near {H.tp(r, 230, 0):.0f} \u00b0F, a sign of air in the system or a wrong temperature reading.</p>
<p>Running pressures are a different check: use the {L('/r410a-superheat-chart/', 'R-410A superheat chart')}, the {L('/superheat-calculator/', 'superheat calculator')} and the {L('/subcooling-calculator/', 'subcooling calculator')}.</p>
{links([('/r410a-pt-chart/', 'R-410A PT chart'), ('/r410a-pt-chart-celsius-bar/', 'R-410A chart in \u00b0C and bar'), ('/r454b-pt-chart/', 'R-454B PT chart'), ('/r32-pt-chart/', 'R-32 PT chart'), ('/r22-vs-r410a/', 'R-22 vs R-410A'), ('/pt-chart/', 'All 32 PT charts')])}
<p class="src">Source: R-410A, R-454B, R-32 and R-22 saturation data from CoolProp 8 (NIST REFPROP-equivalent equations of state), each checked against published manufacturer charts within 1.0 \u00b0F (see the individual PT chart pages).</p>
{faq_html(faqs)}
</article>'''
    title = 'R-410A Standing Pressure Chart by Outdoor Temperature'
    desc = f'R-410A standing pressure chart: equalized pressure from 40 to 110 \u00b0F (about {p70:.0f} psig at 70 \u00b0F), with R-454B, R-32 and R-22 and how to read it.'
    page(path, title, desc, body, crumbs=[('PT Charts', '/pt-chart/'), ('R-410A', '/r410a-pt-chart/'), ('Standing pressure', path)], section='/pt-chart/',
         schema=[article_ld(title, desc, path, '2026-12-07'), faq_ld(faqs)], reviewed='2026-12-07')

    # superheat chart
    path = '/r410a-superheat-chart/'
    rows = []
    for P in range(90, 166, 5):
        sat = H.tp(r, P, 1)
        rows.append([f'{P} psig', f'{sat:.1f} \u00b0F'] + [f'{sat + sh:.0f} \u00b0F' for sh in (5, 10, 15, 20)])
    t40 = H.pf(r, 40, 1)
    trows = []
    for wb in (56, 60, 64, 68, 72):
        cells = [f'{wb} \u00b0F WB']
        for db in (70, 80, 90, 100):
            v = (3 * wb - 80 - db) / 2
            cells.append(f'{v:.0f}' if v >= 5 else 'below 5')
        trows.append(cells)
    sel = H.calc_select()
    faqs = [('What is a good superheat for R-410A?', 'There is no single number. On TXV or EEV systems the valve sets superheat and the charge is checked by subcooling against the value on the unit. On fixed-orifice (piston) systems the correct superheat depends on indoor wet bulb and outdoor dry bulb: use the manufacturer\u2019s charging chart or our target superheat calculator.'),
            ('How do I read an R-410A superheat chart?', f'Find your suction pressure in the left column; the next column is the saturated (dew) temperature. Subtract it from the suction line temperature. Example: 120 psig is {H.tp(r, 120, 1):.1f} \u00b0F saturated, so a 53 \u00b0F suction line means about {53 - H.tp(r, 120, 1):.0f} \u00b0F superheat.'),
            ('What suction pressure is a 40 \u00b0F evaporator on R-410A?', f'About {t40:.0f} psig (dew pressure at 40 \u00b0F).'),
            ('Does R-410A use dew or bubble for superheat?', 'Dew. R-410A is a near-azeotropic blend with very little glide, so the two values differ by a fraction of a degree, but superheat is always measured from the dew point.')]
    body = f'''<article><h1>R-410A Superheat Chart</h1>
<p class="lead">Suction pressure to saturated temperature for R-410A, with the suction-line temperature you would read at 5, 10, 15 and 20 \u00b0F of superheat. Use it to check a reading at a glance, or enter your numbers in the calculator.</p>
<section class="tool"><h2>R-410A superheat calculator</h2>
<div class="calc" data-tool="sh"><div class="row"><label>Refrigerant {sel}</label></div>
<div class="row"><label>Suction pressure <input type="number" inputmode="decimal" step="any" data-p value="120"></label><label>Pressure unit <select data-pu><option value="psig">psig</option><option value="kpa">kPa (gauge)</option><option value="bar">bar (gauge)</option></select></label></div>
<div class="row"><label>Suction line temp <input type="number" inputmode="decimal" step="any" data-t value="53"></label><label>Temp unit <select data-tu><option value="F">\u00b0F</option><option value="C">\u00b0C</option></select></label></div>
<output class="res" data-out aria-live="polite"></output></div></section>
<h2>R-410A superheat chart: suction pressure to line temperature</h2>
{table(['Suction pressure', 'Saturated (dew) temp', 'Line temp at 5 \u00b0F SH', 'at 10 \u00b0F SH', 'at 15 \u00b0F SH', 'at 20 \u00b0F SH'], rows, cls='data chart')}
<p>Saturated temperatures are R-410A dew points from our {L('/r410a-pt-chart/', 'R-410A PT chart')}. Superheat = suction line temperature \u2212 saturated temperature.</p>
<h2>Target superheat for fixed-orifice R-410A systems</h2>
<p>A fixed metering device cannot adjust to load, so the correct superheat changes with conditions. The approximation used by our {L('/target-superheat-calculator/', 'target superheat calculator')} is (3 \u00d7 indoor wet bulb \u2212 80 \u2212 outdoor dry bulb) \u00f7 2:</p>
{table(['Indoor WB \\ Outdoor DB', '70 \u00b0F', '80 \u00b0F', '90 \u00b0F', '100 \u00b0F'], trows)}
<p>The manufacturer\u2019s charging chart for the unit always takes priority. Below about 5 \u00b0F, do not charge by superheat; follow the manufacturer\u2019s procedure.</p>
<h2>TXV systems: why superheat is not the charging target</h2>
<p>On a TXV or electronic expansion valve system the valve holds evaporator superheat roughly constant, so adding or removing refrigerant changes subcooling, not superheat. Charge those systems to the subcooling on the rating plate with the {L('/subcooling-calculator/', 'subcooling calculator')}, then confirm superheat is reasonable. A very high superheat on a TXV system points to low charge, a restriction or a valve problem; a very low one to an overfeeding valve or a loose sensing bulb. Background: {L('/blog/fixed-orifice-vs-txv-how-to-tell/', 'fixed orifice vs TXV')} and {L('/blog/superheat-vs-subcooling/', 'superheat vs subcooling')}.</p>
<h2>Example</h2>
<p>A piston system on an 80 \u00b0F day with 64 \u00b0F indoor wet bulb has a target of about {(3 * 64 - 80 - 80) / 2:.0f} \u00b0F. The gauges read 125 psig: {H.tp(r, 125, 1):.1f} \u00b0F saturated. A target of {(3 * 64 - 80 - 80) / 2:.0f} \u00b0F means the suction line should read about {H.tp(r, 125, 1) + 16:.0f} \u00b0F. If it reads 70 \u00b0F (superheat {70 - H.tp(r, 125, 1):.0f} \u00b0F), the system is likely undercharged, after airflow has been checked.</p>
{links([('/superheat-calculator/', 'Superheat calculator'), ('/target-superheat-calculator/', 'Target superheat calculator'), ('/r410a-standing-pressure-chart/', 'R-410A standing pressure'), ('/r410a-pt-chart/', 'R-410A PT chart'), ('/subcooling-calculator/', 'Subcooling calculator'), ('/r454b-pt-chart/', 'R-454B PT chart')])}
<p class="src">Source: R-410A dew-point data from CoolProp 8 (NIST REFPROP-equivalent), checked against published manufacturer charts within 1.0 \u00b0F. Target superheat: widely used approximation of manufacturer fixed-orifice charging tables; the unit\u2019s own chart takes priority.</p>
{faq_html(faqs)}
</article>'''
    title = 'R-410A Superheat Chart: Suction Pressure to Line Temp'
    desc = 'R-410A superheat chart: suction pressure to saturated temperature and the line temperature at 5\u201320 \u00b0F superheat, plus target superheat and a calculator.'
    page(path, title, desc, body, crumbs=[('HVAC Calcs', '/hvac-calculators/'), ('R-410A superheat chart', path)], section='/hvac-calculators/',
         schema=[app_ld('R-410A superheat calculator', desc, path), article_ld(title, desc, path, '2026-12-07'), faq_ld(faqs)], reviewed='2026-12-07')


def seo_pages():
    vd_chart()
    al_chart()
    wire_size_chart()
    hvac_new()


# ---------------------------------------------------------------- link blocks for existing pages (EXTRA, before the FAQ)
def extras():
    return {
        '/wire-ampacity-chart/': f'''<h2>NEC Table 310.16 in short</h2>
<p>NEC Table 310.16 (numbered 310-16 in older editions, and 310.15(B)(16) in the 2014 and 2017 NEC) is the base ampacity table most electricians mean when they say \u201cthe ampacity table\u201d: insulated conductors up to 2,000 V, not more than three current-carrying conductors in a raceway, cable or directly buried, at 30 \u00b0C (86 \u00b0F) ambient. It has three copper and three aluminum columns for 60, 75 and 90 \u00b0C insulation. Other tables (310.17 to 310.21) cover conductors in free air and other conditions; this chart reproduces 310.16 only.</p>
<p>More views of the same table: {L('/aluminum-wire-ampacity-chart/', 'aluminum wire ampacity chart')}, {L('/wire-size-chart/', 'wire size chart by amps')} (breaker to wire size) and {L('/voltage-drop-chart/', 'voltage drop chart')} for long runs.</p>''',
        '/voltage-drop-calculator/': f'<p>Prefer a table? The {L("/voltage-drop-chart/", "voltage drop chart")} lists the maximum one-way length for 14 AWG to 4/0 at 120 V and 240 V, and the {L("/wire-size-chart/", "wire size chart")} gives the minimum size by breaker amps.</p>',
        '/superheat-calculator/': f'<p>R-410A quick reference: the {L("/r410a-superheat-chart/", "R-410A superheat chart")} lists suction pressure, saturated temperature and line temperature at 5\u201320 \u00b0F of superheat; equalized pressures are in the {L("/r410a-standing-pressure-chart/", "R-410A standing pressure chart")}.</p>',
        '/r410a-pt-chart/': f'<h2>R-410A standing pressure and superheat</h2><p>Off-cycle (equalized) pressures by outdoor temperature are in the {L("/r410a-standing-pressure-chart/", "R-410A standing pressure chart")}; running suction pressures converted to superheat are in the {L("/r410a-superheat-chart/", "R-410A superheat chart")}.</p>',
        '/target-superheat-calculator/': f'<p>For R-410A, the {L("/r410a-superheat-chart/", "R-410A superheat chart")} converts suction pressure to saturated temperature and shows the line temperature for each superheat value.</p>',
        '/blog/non-condensables-high-standing-pressure/': f'<p>Normal equalized pressures for R-410A, R-454B, R-32 and R-22: {L("/r410a-standing-pressure-chart/", "standing pressure chart")}.</p>',
        '/blog/voltage-drop-3-percent-rule/': f'<p>Maximum lengths at 3% for every common size: {L("/voltage-drop-chart/", "voltage drop chart")}.</p>',
        '/blog/60c-75c-90c-ampacity-columns-explained/': f'<p>Minimum wire size for every breaker from 15 to 200 A in both columns: {L("/wire-size-chart/", "wire size chart by amps")}; aluminum values: {L("/aluminum-wire-ampacity-chart/", "aluminum ampacity chart")}.</p>',
        '/water-heater-age/': f'''<h2>Water heater age decoders by brand</h2>
<p>Each brand page explains where the serial number is printed, which characters hold the year and month, and the manufacturer source we used:</p>
{links([('/bradford-white-water-heater-age/', 'Bradford White'), ('/rheem-water-heater-age/', 'Rheem'), ('/ruud-water-heater-age/', 'Ruud'), ('/richmond-water-heater-age/', 'Richmond'), ('/ge-water-heater-age/', 'GE (Rheem-built)'), ('/ao-smith-water-heater-age/', 'A.O. Smith'), ('/state-water-heater-age/', 'State'), ('/american-water-heater-age/', 'American'), ('/whirlpool-water-heater-age/', 'Whirlpool')])}
<p>Guides: {L('/blog/how-to-tell-water-heater-age/', 'how to tell a water heater\u2019s age')} and {L('/blog/bradford-white-serial-number-year-letter-code/', 'the Bradford White year letter code')}. Air conditioners and furnaces: {L('/hvac-age-by-serial-number/', 'HVAC age by serial number')}.</p>''',
        '/gas-pipe-sizing/': f'<p>Most-used table: {L("/natural-gas-pipe-sizing-chart/", "natural gas pipe sizing chart (black iron, 0.5 in. w.c. drop)")}; the stricter {L("/natural-gas-pipe-sizing-chart-0-3-inch-drop/", "0.3 in. w.c. version")} and {L("/propane-gas-pipe-sizing-chart/", "propane chart")}.</p>',
        '/blog/gas-pipe-sizing-longest-length-method/': f'<p>Table used in the example: {L("/natural-gas-pipe-sizing-chart/", "natural gas pipe sizing chart, Schedule 40 black iron, 0.5 in. w.c. drop")}.</p>',
        '/blog/btu-to-cfh-gas-conversion/': f'<p>Once you have CFH, size the pipe with the {L("/natural-gas-pipe-sizing-chart/", "natural gas pipe sizing chart")}.</p>',
    }


def hub_extras():
    new_el = links([('/wire-size-chart/', 'Wire size chart by amps'), ('/aluminum-wire-ampacity-chart/', 'Aluminum wire ampacity chart'), ('/voltage-drop-chart/', 'Voltage drop chart (120 V / 240 V)')])
    new_hv = links([('/r410a-superheat-chart/', 'R-410A superheat chart'), ('/r410a-standing-pressure-chart/', 'R-410A standing pressure chart')])
    return {
        '/electrical/': f'<h2>Quick charts</h2>{new_el}',
        '/hvac-calculators/': f'<h2>R-410A quick charts</h2>{new_hv}',
        '/pt-chart/': f'<h2>R-410A field charts</h2>{new_hv}',
        '/': f'<h2>Popular quick charts</h2>' + links([('/wire-ampacity-chart/', 'NEC ampacity table 310.16'), ('/wire-size-chart/', 'Wire size chart by amps'), ('/voltage-drop-chart/', 'Voltage drop chart'),
                                                      ('/r410a-standing-pressure-chart/', 'R-410A standing pressure'), ('/r410a-superheat-chart/', 'R-410A superheat chart'), ('/natural-gas-pipe-sizing-chart/', 'Natural gas pipe sizing chart'),
                                                      ('/water-heater-age/', 'Water heater age by serial number'), ('/box-fill-calculator/', 'Box fill chart')]),
    }
