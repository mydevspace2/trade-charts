"""Post 44 (run 2026-12-16)."""
import json, os
from core import table
from posts5 import L, sources

SLUG = 'how-many-wires-in-rigid-conduit'
NEW_POSTS = [
 (SLUG, 'How Many Wires Fit in Rigid Conduit? RMC Chart, 1/2 to 4 Inch',
  'How many wires fit in rigid conduit (RMC)? THHN counts by AWG for 1/2 to 4 inch at the 40% NEC fill limit, with worked examples and RMC vs EMT.', '2026-12-16'),
]
_E = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'electrical.json')))
_P = _E['conduit']['RMC']
_T = _E['conduit']['EMT']
_A = _E['wire_area']['THHN']
SIZES = ('1/2', '3/4', '1', '1-1/4', '1-1/2', '2', '2-1/2', '3', '3-1/2', '4')


def cnt(area, w):
    return int(area / _A[w] + 1e-9)


def bodies():
    rows = []
    for s in SIZES:
        a = _P[s]['a40']
        rows.append((s.replace('-', ' ') + ' in', f'{_P[s]["area"]:.3f}', f'{a:.3f}', *[str(cnt(a, w)) for w in ('14', '12', '10', '8', '6')]))
    t1 = table(['Trade size', 'Total area (sq in)', '40 % area (sq in)', '14 AWG', '12 AWG', '10 AWG', '8 AWG', '6 AWG'], rows)
    rows2 = []
    for s in ('1/2', '3/4', '1', '1-1/4', '1-1/2', '2'):
        p, e = cnt(_P[s]['a40'], '12'), cnt(_T[s]['a40'], '12')
        rows2.append((s.replace('-', ' ') + ' in', str(p), str(e), str(p - e)))
    t2 = table(['Trade size', '12 AWG in rigid (RMC)', '12 AWG in EMT', 'Rigid holds more by'], rows2)
    big = table(['Wire', 'Area each (sq in)', '2 in', '3 in', '4 in'], [
        (f'{w} AWG THHN', f'{_A[w]:.4f}', str(cnt(_P['2']['a40'], w)), str(cnt(_P['3']['a40'], w)), str(cnt(_P['4']['a40'], w)))
        for w in ('4', '2', '1/0', '4/0')])
    e1 = 9 * _A['12']
    e2 = 3 * _A['6'] + _A['10']
    e3 = 4 * _A['1/0'] + _A['6']
    n60 = cnt(_P['1']['area'] * 0.6, '12')
    return {SLUG: f'''
<p class="lead">At the NEC 40 % limit, 1 inch rigid metal conduit (RMC) holds {cnt(_P['1']['a40'],'12')} conductors of 12 AWG THHN, 3/4 inch holds {cnt(_P['3/4']['a40'],'12')} and 2 inch holds {cnt(_P['2']['a40'],'12')}. Rigid conduit has a larger inside area than EMT of the same trade size, so it holds a few more wires.</p>
<h2>How the count works for rigid conduit</h2>
<p>NEC Chapter 9 Table 4 lists the internal area of rigid metal conduit (Article 344) for each trade size. Table 1 allows 40 % of that area when three or more conductors share the conduit. Divide the 40 % area by the Table 5 area of one conductor and round down. For 1 inch RMC: 0.887 \u00d7 0.40 = 0.355 sq in, and 0.355 \u00f7 0.0133 (12 AWG THHN) = {0.355/0.0133:.1f}, so {cnt(_P['1']['a40'],'12')} wires. The {L('/rigid-conduit-fill-chart/', 'rigid conduit fill chart')} has the full area table, and the {L('/conduit-fill-calculator/', 'conduit fill calculator')} handles any mix of wires.</p>
<h2>Maximum THHN wires in rigid conduit</h2>
{t1}
<p>All counts assume identical conductors and include neutrals and equipment grounds. With two conductors the limit becomes 31 % of the area, and with one conductor it is 53 %. Printed 40 % columns and a calculated 40 % can differ by 0.001 sq in, so check a count that lands right on the limit against the actual area.</p>
<h2>Larger conductors in 2, 3 and 4 inch rigid</h2>
{big}
<p>Feeders use fewer, larger wires, so check the exact area. One 4/0 AWG conductor is 0.3237 sq in, so 2 inch RMC (1.363 sq in at 40 %) holds {cnt(_P['2']['a40'],'4/0')} of them.</p>
<h2>Rigid vs EMT: how much extra room?</h2>
{t2}
<p>Table 4 gives RMC a slightly larger internal area than EMT in every trade size, so a count that just fails in EMT can pass in rigid. The {L('/blog/emt-vs-pvc-vs-rigid-conduit/', 'EMT vs PVC vs rigid conduit guide')} compares cost, strength and where each is allowed, and the {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')} has the thin-wall numbers.</p>
<h2>Worked examples</h2>
<ul>
<li><strong>Nine 12 AWG wires in 1/2 inch rigid.</strong> Total area is 9 \u00d7 0.0133 = {e1:.4f} sq in. The limit is 0.125 sq in, so it fits with a margin of {0.125-e1:.4f} (the table shows a maximum of {cnt(_P['1/2']['a40'], '12')}).</li>
<li><strong>Three 6 AWG plus one 10 AWG ground.</strong> 3 \u00d7 0.0507 + 0.0211 = {e2:.4f} sq in. The 3/4 inch limit is 0.220 sq in, so it fits.</li>
<li><strong>Four 1/0 AWG plus one 6 AWG ground.</strong> 4 \u00d7 0.1855 + 0.0507 = {e3:.4f} sq in. 1-1/2 inch RMC allows only 0.829, so you need 2 inch (1.363).</li>
</ul>
<h2>Short nipples</h2>
<p>A nipple of 24 inches or less may be filled to 60 % under Table 1, Note 4. For 1 inch RMC that is 0.887 \u00d7 0.6 = {0.887*0.6:.3f} sq in, or {n60} conductors of 12 AWG. The nipple allowance does not apply to a full run.</p>
<h2>Fill is only part of the design</h2>
<ul>
<li>More than three current-carrying conductors in one conduit trigger the NEC 310.15 adjustment factors. See the {L('/blog/ampacity-derating-bundled-conductors/', 'derating guide')}.</li>
<li>Rigid steel is an approved equipment grounding path, but if you run a separate grounding conductor it still counts in the fill.</li>
<li>Threaded RMC is usually chosen for service masts, hazardous locations and places where physical damage is likely.</li>
</ul>
<p>The {L('/blog/conduit-fill-40-percent-rule/', '40 percent rule guide')} walks through the method. Your local inspector and local amendments decide what is acceptable on your job.</p>
{sources([('https://wiresizing.com/conduit-fill/rigid/', 'WireSizing: rigid (RMC) conduit fill chart, NEC Table 4, Table 1'), ('http://necaibewelectricians.com/wp-content/uploads/2013/11/Table_4-Dimensions-and-Percent-Area-of-Conduit-.pdf', 'NEC Table 4: Article 344 Rigid Metal Conduit (RMC) dimensions and percent area')])}
'''}

FAQS = {SLUG: [
  ('How many 12 gauge wires fit in 1 inch rigid conduit?', '26 THHN conductors of 12 AWG fit in 1 inch RMC at the 40 % limit of 0.355 sq in.'),
  ('How many wires fit in 3/4 inch rigid conduit?', '16 conductors of 12 AWG THHN, 22 of 14 AWG or 10 of 10 AWG fit in 3/4 inch RMC.'),
  ('Does rigid conduit hold more wires than EMT?', 'Yes, slightly. RMC has a larger internal area than EMT of the same trade size.'),
  ('Do ground wires count in rigid conduit fill?', 'A separate grounding conductor counts at its actual area, even though rigid steel can also serve as a ground path.'),
  ('Is IMC the same as rigid for conduit fill?', 'No. IMC has its own Table 4 areas and is slightly different, so use the IMC chart for it.')]}
RELATED_GUIDES = {p: [(SLUG, 'How many wires fit in rigid conduit')] for p in ('/rigid-conduit-fill-chart/', '/conduit-fill-calculator/')}

import core as _core
_core.SEO_TITLES['/blog/how-many-wires-in-rigid-conduit/'] = 'How Many Wires Fit in Rigid Conduit? RMC Chart'
