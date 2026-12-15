"""Post 43 (run 2026-12-15)."""
import json, os
from core import table
from posts5 import L, sources

SLUG = 'how-many-wires-in-pvc-conduit'
NEW_POSTS = [
 (SLUG, 'How Many Wires Fit in PVC Conduit? Schedule 40 Chart, 1/2 to 4 Inch',
  'How many wires fit in PVC conduit? Schedule 40 THHN counts by AWG for 1/2 to 4 inch at the 40% NEC fill limit, with worked examples and PVC vs EMT.', '2026-12-15'),
]
_E = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'electrical.json')))
_P = _E['conduit']['PVC-40']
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
        rows2.append((s.replace('-', ' ') + ' in', str(p), str(e), str(e - p)))
    t2 = table(['Trade size', '12 AWG in PVC Sch 40', '12 AWG in EMT', 'EMT holds more by'], rows2)
    big = table(['Wire', 'Area each (sq in)', '2 in', '3 in', '4 in'], [
        (f'{w} AWG THHN', f'{_A[w]:.4f}', str(cnt(_P['2']['a40'], w)), str(cnt(_P['3']['a40'], w)), str(cnt(_P['4']['a40'], w)))
        for w in ('4', '2', '1/0', '4/0')])
    e1 = 6 * _A['12'] + _A['12']
    e2 = 3 * _A['6'] + _A['10']
    e3 = 4 * _A['1/0'] + _A['6']
    n60 = cnt(_P['1']['area'] * 0.6, '12')
    return {SLUG: f'''
<p class="lead">At the NEC 40 % limit, 1 inch Schedule 40 PVC holds 25 conductors of 12 AWG THHN, 3/4 inch holds 15 and 2 inch holds 98. PVC has a thicker wall than EMT, so each size holds fewer wires than the same size of EMT.</p>
<h2>How the count works for PVC</h2>
<p>NEC Chapter 9 Table 4 lists the internal area of rigid PVC Schedule 40 (Article 352) for each trade size. Table 1 allows 40 % of that area when three or more conductors share the conduit. Divide the 40 % area by the Table 5 area of one conductor and round down. For 1 inch PVC: 0.832 \u00d7 0.40 = 0.333 sq in, and 0.333 \u00f7 0.0133 (12 AWG THHN) = 25.0, so 25 wires. Use the {L('/pvc-conduit-fill-chart/', 'PVC conduit fill chart')} for the full area table, or the {L('/conduit-fill-calculator/', 'conduit fill calculator')} for any mix of wires.</p>
<h2>Maximum THHN wires in Schedule 40 PVC</h2>
{t1}
<p>All counts assume identical conductors, and they include neutrals and equipment grounds. The 40 % area for two conductors drops to 31 % and for a single conductor rises to 53 % of the total area. The individual size pages, for example {L('/1-pvc-conduit-fill/', '1 inch PVC')} and {L('/3-4-pvc-conduit-fill/', '3/4 inch PVC')}, show those limits.</p>
<h2>Larger conductors in 2, 3 and 4 inch PVC</h2>
{big}
<p>Feeders use fewer, larger wires, so check the exact area. One 4/0 AWG conductor is 0.3237 sq in, which is why 2 inch PVC (1.316 sq in) holds only four of them.</p>
<h2>PVC vs EMT: how much capacity do you lose?</h2>
{t2}
<p>The difference is largest in the small sizes, where the thicker wall costs a few wires. When you convert a design from EMT to PVC, recheck every raceway rather than assuming it fits. The {L('/blog/emt-vs-pvc-vs-rigid-conduit/', 'EMT vs PVC vs rigid conduit guide')} compares the materials, and the {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')} has the metal-tube numbers.</p>
<h2>Worked examples</h2>
<ul>
<li><strong>Seven 12 AWG wires in 1/2 inch PVC.</strong> Total area is 7 \u00d7 0.0133 = {e1:.4f} sq in. The limit is 0.114 sq in, so it fits (the table shows a maximum of {cnt(_P['1/2']['a40'], '12')}).</li>
<li><strong>Three 6 AWG plus one 10 AWG ground.</strong> 3 \u00d7 0.0507 + 0.0211 = {e2:.4f} sq in. That is under the 3/4 inch PVC limit of 0.203 sq in, so it fits.</li>
<li><strong>Four 1/0 AWG plus one 6 AWG ground.</strong> 4 \u00d7 0.1855 + 0.0507 = {e3:.4f} sq in. That needs 2 inch PVC (1.316 sq in) at least; 1-1/2 inch allows only 0.794.</li>
</ul>
<h2>Short nipples and Schedule 80</h2>
<p>A nipple of 24 inches or less may be filled to 60 % under Table 1, Note 4. For 1 inch PVC that is 0.499 sq in, or {n60} conductors of 12 AWG. Schedule 80 PVC has an even thicker wall and a smaller internal area, so do not use the Schedule 40 counts above for it; use the {L('/pvc-schedule-80-conduit-fill-chart/', 'Schedule 80 chart')} instead.</p>
<h2>Fill is only part of the design</h2>
<ul>
<li>More than three current-carrying conductors in one conduit trigger the NEC 310.15 adjustment factors. See the {L('/blog/ampacity-derating-bundled-conductors/', 'derating guide')}.</li>
<li>PVC expands and contracts with temperature, so long runs need expansion fittings.</li>
<li>PVC does not serve as an equipment ground, so a grounding conductor must be pulled and counted in the fill.</li>
</ul>
<p>The {L('/blog/conduit-fill-40-percent-rule/', '40 percent rule guide')} walks through the method. Your local inspector and local amendments decide what is acceptable on your job.</p>
{sources([('https://wiresizing.com/conduit-fill/pvc/', 'WireSizing: PVC Schedule 40 conduit fill chart (Table 4, Table 1, Table 5)'), ('https://www.lorisweb.com/CMGT235/DIS26/Chapter%209%20NEC%202017%20Table%204%20PVC.pdf', 'NEC 2017 Chapter 9 Table 4: Articles 352 and 353 PVC Schedule 40')])}
'''}

FAQS = {SLUG: [
  ('How many 12 gauge wires fit in 1 inch PVC conduit?', '25 THHN conductors of 12 AWG fit in 1 inch Schedule 40 PVC at the 40 % limit of 0.333 sq in.'),
  ('How many wires fit in 3/4 inch PVC?', '15 conductors of 12 AWG THHN, 20 of 14 AWG or 9 of 10 AWG fit in 3/4 inch Schedule 40 PVC.'),
  ('Does PVC hold fewer wires than EMT?', 'Yes. PVC Schedule 40 has thicker walls, so each trade size has less internal area than EMT.'),
  ('Do ground wires count in PVC conduit fill?', 'Yes. Because PVC is not a grounding path, a grounding conductor is required and counts at its actual area.'),
  ('Can I use these counts for Schedule 80 PVC?', 'No. Schedule 80 has a smaller internal area, so use the Schedule 80 chart.')]}
RELATED_GUIDES = {p: [(SLUG, 'How many wires fit in PVC conduit')] for p in ('/pvc-conduit-fill-chart/', '/conduit-fill-calculator/', '/1-pvc-conduit-fill/')}

import core as _core
_core.SEO_TITLES['/blog/how-many-wires-in-pvc-conduit/'] = 'How Many Wires Fit in PVC Conduit? Sch 40 Chart'
