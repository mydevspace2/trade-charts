"""Post 46 (run 2026-12-18)."""
import json, os
from core import table
from posts5 import L, sources

SLUG = 'how-many-wires-in-liquid-tight-conduit'
NEW_POSTS = [
 (SLUG, 'How Many Wires Fit in Liquid-Tight Conduit? LFMC Chart',
  'How many wires fit in liquidtight flexible metal conduit (LFMC, Sealtite)? THHN counts by AWG for 3/8 to 4 inch at the 40% NEC fill limit, with worked examples.', '2026-12-18'),
]
_E = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'electrical.json')))
_F = _E['conduit']['LFMC']
_L = _E['conduit']['FMC']
_T = _E['conduit']['EMT']
_A = _E['wire_area']['THHN']
SIZES = ('3/8', '1/2', '3/4', '1', '1-1/4', '1-1/2', '2', '2-1/2', '3', '3-1/2', '4')


def cnt(area, w):
    return int(area / _A[w] + 1e-9)


def bodies():
    rows = []
    for s in SIZES:
        a = _F[s]['a40']
        rows.append((s.replace('-', ' ') + ' in', f'{_F[s]["area"]:.3f}', f'{a:.3f}', *[str(cnt(a, w)) for w in ('14', '12', '10', '8', '6')]))
    t1 = table(['Trade size', 'Total area (sq in)', '40 % area (sq in)', '14 AWG', '12 AWG', '10 AWG', '8 AWG', '6 AWG'], rows)
    rows2 = []
    for s in ('1/2', '3/4', '1', '1-1/4', '1-1/2', '2'):
        l, f, e = cnt(_F[s]['a40'], '12'), cnt(_L[s]['a40'], '12'), cnt(_T[s]['a40'], '12')
        rows2.append((s.replace('-', ' ') + ' in', str(f), str(l), str(e)))
    t2 = table(['Trade size', '12 AWG in liquid-tight (LFMC)', '12 AWG in standard flex (FMC)', '12 AWG in EMT'], rows2)
    t3 = table(['Trade size', '31 % area (sq in)', '12 AWG (2 wires)', '10 AWG (2 wires)', '53 % area (sq in)', '12 AWG (1 wire)'], [
        (s.replace('-', ' ') + ' in', f'{_F[s]["a31"]:.3f}', str(cnt(_F[s]['a31'], '12')), str(cnt(_F[s]['a31'], '10')), f'{_F[s]["a53"]:.3f}', str(cnt(_F[s]['a53'], '12')))
        for s in ('3/8', '1/2', '3/4', '1', '1-1/4', '1-1/2')])
    big = table(['Wire', 'Area each (sq in)', '1 in', '1-1/2 in', '2 in', '3 in'], [
        (f'{w} AWG THHN', f'{_A[w]:.4f}', str(cnt(_F['1']['a40'], w)), str(cnt(_F['1-1/2']['a40'], w)), str(cnt(_F['2']['a40'], w)), str(cnt(_F['3']['a40'], w)))
        for w in ('4', '2', '1/0', '4/0')])
    e1 = 4 * _A['12'] + _A['12']
    e2 = 3 * _A['10'] + _A['10']
    e3 = 3 * _A['6'] + _A['10']
    return {SLUG: f'''
<p class="lead">At the NEC 40 % limit, 1/2 inch liquidtight flexible metal conduit (LFMC, often called Sealtite) holds {cnt(_F['1/2']['a40'],'12')} conductors of 12 AWG THHN, 3/4 inch holds {cnt(_F['3/4']['a40'],'12')} and 1 inch holds {cnt(_F['1']['a40'],'12')}. It is the wet-location cousin of standard flex, with a plastic jacket over the metal core, and it is sized from its own Table 4 row.</p>
<h2>How the count works for liquidtight conduit</h2>
<p>NEC Chapter 9 Table 4 lists the internal area of liquidtight flexible metal conduit (Article 350) for each trade size. Table 1 allows 40 % of that area when three or more conductors share the conduit (over 2 conductors). Divide the 40 % area by the Table 5 area of one conductor and round down. For 1/2 inch LFMC: {_F['1/2']['area']:.3f} \u00d7 0.40 = {_F['1/2']['a40']:.3f} sq in, and {_F['1/2']['a40']:.3f} \u00f7 0.0133 (12 AWG THHN) = {_F['1/2']['a40']/0.0133:.1f}, so {cnt(_F['1/2']['a40'],'12')} wires. The {L('/liquid-tight-conduit-fill-chart/', 'liquid-tight conduit fill chart')} has the full area table, and the {L('/conduit-fill-calculator/', 'conduit fill calculator')} handles any mix of wires.</p>
<h2>Maximum THHN wires in liquid-tight conduit</h2>
{t1}
<p>All counts assume identical conductors and include neutrals and equipment grounds that are installed. With two conductors the limit becomes 31 % of the area, and with one conductor it is 53 %. Liquidtight conduit is sized like any other raceway, but Article 350 also limits where it can be used and how long a run can be before a separate grounding conductor is needed.</p>
<h2>Liquid-tight vs standard flex vs EMT</h2>
{t2}
<p>Standard flexible metal conduit has its own Table 4 row, so use the {L('/flex-conduit-fill-chart/', 'flex conduit fill chart')} for it. The {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')} has the thin-wall numbers.</p>
<h2>Two wires and one wire in liquid-tight</h2>
{t3}
<p>With exactly two conductors Table 1 allows 31 % of the area, and a single conductor may fill 53 %. These columns matter for short whips feeding a single motor or a two-wire control run. The 31 % area for 1/2 inch LFMC is {_F['1/2']['a31']:.3f} sq in and for 3/4 inch it is {_F['3/4']['a31']:.3f} sq in.</p>
<h2>Larger conductors in liquid-tight</h2>
{big}
<p>LFMC is rarely used for feeders, but large whips to transformers and generators exist. One 4/0 AWG THHN conductor is 0.3237 sq in, so a single 4/0 fits in 2 inch LFMC by a wide margin ({cnt(_F['2']['a40'],'4/0')} at the 40 % limit).</p>
<h2>How to size liquid-tight for your wires, step by step</h2>
<ol>
<li>List every conductor in the conduit, including neutral and any separate ground.</li>
<li>Look up each conductor area in Table 5 (THHN 12 AWG is 0.0133 sq in, 10 AWG is 0.0211, 8 AWG is 0.0366, 6 AWG is 0.0507).</li>
<li>Add the areas together.</li>
<li>Pick the smallest trade size whose 40 % area (31 % for two wires) is at least that total.</li>
<li>Check ampacity derating if more than three current-carrying conductors are bundled.</li>
</ol>
<h2>Worked examples</h2>
<ul>
<li><strong>Five 12 AWG wires (4 hot/neutral plus ground) in 1/2 inch LFMC.</strong> Total area is 5 \u00d7 0.0133 = {e1:.4f} sq in. The limit is {_F['1/2']['a40']:.3f}, so it fits.</li>
<li><strong>Four 10 AWG wires in 1/2 inch LFMC.</strong> 4 \u00d7 0.0211 = {e2:.4f} sq in against a limit of {_F['1/2']['a40']:.3f}, so it fits ({cnt(_F['1/2']['a40'],'10')} is the maximum).</li>
<li><strong>Three 6 AWG plus one 10 AWG ground in 3/4 inch LFMC.</strong> 3 \u00d7 0.0507 + 0.0211 = {e3:.4f} sq in. The 3/4 inch limit is {_F['3/4']['a40']:.3f}, so it fits.</li>
</ul>
<h2>Using liquid-tight on real jobs</h2>
<ul>
<li>LFMC is chosen for short connections to outdoor condensing units, pumps, motors and other equipment in wet or oily locations. See the {L('/blog/emt-vs-pvc-vs-rigid-conduit/', 'EMT vs PVC vs rigid conduit guide')} for how it compares with fixed raceways.</li>
<li>More than three current-carrying conductors in one conduit trigger the NEC 310.15 adjustment factors. See the {L('/blog/ampacity-derating-bundled-conductors/', 'derating guide')}.</li>
<li>If you run a separate grounding conductor in the conduit, it counts in the fill at its actual area.</li>
<li>Check the area of the actual wire type you buy. XHHW-2 and THWN-2 areas differ from THHN, so use the calculator for them.</li>
</ul>
<p>The {L('/blog/conduit-fill-40-percent-rule/', '40 percent rule guide')} walks through the method. Your local inspector and local amendments decide what is acceptable on your job.</p>
{sources([('http://necaibewelectricians.com/wp-content/uploads/2013/11/Table_4-Dimensions-and-Percent-Area-of-Conduit-.pdf', 'NEC Table 4 (2011 ed.): Article 350 Liquidtight Flexible Metal Conduit (LFMC) dimensions and percent area')])}
'''}

FAQS = {SLUG: [
  ('How many 12 gauge wires fit in 1/2 inch liquid-tight conduit?', f'{cnt(_F["1/2"]["a40"],"12")} THHN conductors of 12 AWG fit in 1/2 inch LFMC at the 40 % limit of {_F["1/2"]["a40"]:.3f} sq in.'),
  ('How many wires fit in 3/4 inch liquid-tight conduit?', f'{cnt(_F["3/4"]["a40"],"12")} conductors of 12 AWG THHN, {cnt(_F["3/4"]["a40"],"14")} of 14 AWG or {cnt(_F["3/4"]["a40"],"10")} of 10 AWG fit in 3/4 inch LFMC.'),
  ('Does liquid-tight conduit hold more wires than EMT?', 'Compare the Table 4 areas: in the table above the 12 AWG counts for LFMC and EMT are shown side by side for each size. Check the row for your size.'),
  ('Do ground wires count in liquid-tight conduit fill?', 'A separate grounding conductor counts at its actual area.'),
  ('Is liquid-tight the same as standard flex (FMC) for conduit fill?', 'No. FMC (Article 348) has its own Table 4 row and different areas, so use the flex conduit chart for it.')]}
RELATED_GUIDES = {p: [(SLUG, 'How many wires fit in liquid-tight conduit')] for p in ('/liquid-tight-conduit-fill-chart/', '/conduit-fill-calculator/')}

import core as _core
_core.SEO_TITLES['/blog/how-many-wires-in-liquid-tight-conduit/'] = 'How Many Wires Fit in Liquid-Tight Conduit? LFMC'
