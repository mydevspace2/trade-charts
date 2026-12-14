"""Post 42 (run 2026-12-14)."""
import json, os
from core import table
from posts5 import L, sources

SLUG = 'how-many-wires-in-3-inch-emt'
NEW_POSTS = [
 (SLUG, 'How Many Wires Fit in 3 Inch EMT? Counts for 14 AWG to 4/0',
  'How many wires fit in 3 inch EMT? 266 of 12 AWG THHN, 167 of 10 AWG, 96 of 8 AWG at the 40% NEC fill limit. Full table, mixed-size examples and nipples.', '2026-12-14'),
]
_E = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'electrical.json')))
_C = _E['conduit']['EMT']['3']
_A = _E['wire_area']['THHN']


def bodies():
    a40 = _C['a40']
    rows = []
    for w in ('14', '12', '10', '8', '6', '4', '3', '2', '1', '1/0', '2/0', '3/0', '4/0'):
        n = int(a40 / _A[w] + 1e-9)
        rows.append((f'{w} AWG THHN', f'{_A[w]:.4f}', str(n), f'{n * _A[w]:.4f}', f'{n * _A[w] / _C["area"] * 100:.1f} %'))
    cnt = table(['Wire', 'Area each (sq in)', 'Max in 3 inch EMT', 'Total area (sq in)', 'Fill of 8.846'], rows)
    e1 = 24 * _A['12'] + 6 * _A['10']
    e2 = 100 * _A['12'] + 30 * _A['10'] + 12 * _A['8']
    e3 = 30 * _A['6'] + 10 * _A['8']
    e4 = 10 * _A['4/0']
    e5 = 10 * _A['4/0'] + _A['6']
    e6 = 11 * _A['4/0']
    def ok(x): return 'Yes' if x <= a40 else 'No'
    mix = table(['Pull', 'Conductors', 'Total area (sq in)', 'Fits 3.538?'], [
        ('Eight 20 A circuits in 12 AWG with 10 AWG grounds', '24 \u00d7 12 AWG + 6 \u00d7 10 AWG', f'{e1:.4f}', ok(e1)),
        ('Mixed bundle of 142 wires', '100 \u00d7 12 + 30 \u00d7 10 + 12 \u00d7 8 AWG', f'{e2:.4f}', ok(e2)),
        ('Thirty 6 AWG plus ten 8 AWG', '30 \u00d7 6 AWG + 10 \u00d7 8 AWG', f'{e3:.4f}', ok(e3)),
        ('Ten 4/0 AWG, no ground in the pipe', '10 \u00d7 4/0 AWG', f'{e4:.4f}', ok(e4)),
        ('Ten 4/0 AWG plus a 6 AWG ground', '10 \u00d7 4/0 AWG + 1 \u00d7 6 AWG', f'{e5:.4f}', ok(e5)),
        ('Eleven 4/0 AWG', '11 \u00d7 4/0 AWG', f'{e6:.4f}', ok(e6))])
    n60 = int(_C['area'] * 0.6 / _A['12'] + 1e-9)
    return {SLUG: f'''
<p class="lead">At the NEC 40 % fill limit, 3 inch EMT holds 266 conductors of 12 AWG THHN, 364 of 14 AWG, 167 of 10 AWG, 96 of 8 AWG and 69 of 6 AWG. Those counts include neutrals and grounds, and they assume every wire is the same size and insulation.</p>
<h2>How the count is calculated</h2>
<p>NEC Chapter 9 Table 4 gives the internal area of 3 inch EMT as 8.846 sq in. Table 1 limits fill to 40 % when three or more conductors share the raceway, so the usable area is 8.846 \u00d7 0.40 = 3.538 sq in. Table 5 lists one 12 AWG THHN conductor at 0.0133 sq in, and 3.538 \u00f7 0.0133 = 266.0, so 266 wires. The same division for each wire size produces the table below. You can check any size with the {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')} or the {L('/conduit-fill-calculator/', 'conduit fill calculator')}.</p>
<h2>Maximum THHN counts in 3 inch EMT</h2>
{cnt}
<p>Each count is the 3.538 sq in limit divided by the Table 5 area, rounded down. Chapter 9, Note 7 lets you round up only when the fraction is 0.8 or more, so a result such as 266.0 for 12 AWG stays at 266. Where only one or two conductors are installed, the limits change to 53 % (4.688 sq in) and 31 % (2.742 sq in).</p>
<h2>Worked examples with mixed sizes</h2>
{mix}
<p>For mixed sizes, add each conductor's Table 5 area and compare the sum with 3.538 sq in. Equipment grounds count too (Chapter 9, Note 3). The last three rows show how quickly large conductors use the space: ten 4/0 AWG conductors total 3.2370 sq in and fit, a 6 AWG ground brings the total to 3.2877, still inside 3.538, but an eleventh 4/0 AWG conductor pushes it to 3.5607 and the pull no longer complies. The {L('/blog/conduit-fill-40-percent-rule/', 'guide to the 40 percent rule')} explains the method step by step, and the {L('/blog/how-many-wires-in-2-1-2-inch-emt/', '3 inch EMT guide')} and {L('/blog/how-many-wires-in-2-inch-emt/', '2 inch EMT guide')} cover the smaller trade sizes.</p>
<h2>Short nipples can be filled to 60 %</h2>
<p>A piece of tubing 24 inches or less between boxes or enclosures may be filled to 60 % under Chapter 9, Table 1, Note 4. For 3 inch EMT that is 5.308 sq in, or {n60} conductors of 12 AWG THHN. Nipples are exempt from the ampacity adjustment, so they are a handy way to carry many conductors between two adjacent enclosures.</p>
<h2>Fill is not the same as ampacity</h2>
<p>Once more than three current-carrying conductors share a raceway, NEC 310.15 adjustment factors apply: 80 % for 4 to 6, 70 % for 7 to 9 and 50 % for 10 to 20 conductors. A 3 inch EMT with 266 loaded 12 AWG wires would carry far less than the wire table suggests. Grounds do not count as current-carrying, but they do take space. See our {L('/blog/ampacity-derating-bundled-conductors/', 'bundled conductor derating guide')} and verify numbers on the {L('/wire-ampacity-chart/', 'wire ampacity chart')}.</p>
<h2>Different insulation changes the answer</h2>
<p>The table above is for THHN or THWN. Other insulation types have different Table 5 areas, so recalculate from the conductor's own area rather than reusing these counts.</p>
<h2>When to move up to 3-1/2 inch</h2>
<ul>
<li>You are within one or two wires of the limit and the run has bends, which makes pulling hard (Table 1 itself suggests a larger raceway for difficult pulls).</li>
<li>You may add circuits later. Pulling extra conductors into an existing tube is far cheaper if the tube has room.</li>
<li>Feeders with large conductors, as in the 4/0 AWG example above. Compare sizes on the {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')}.</li>
</ul>
<p>Your local inspector and any local amendments decide what is acceptable on your job.</p>
{sources([('https://wiresizing.com/conduit-fill/emt/3-inch/', 'WireSizing: 3 inch EMT conduit fill (Table 4 and 5 areas)'), ('https://www.lorisweb.com/CMGT235/DIS26/Chapter%209%20NEC%202017.pdf', 'NEC 2017 Chapter 9 Tables (Table 1 fill percentages and notes)')])}
'''}

FAQS = {SLUG: [
  ('How many 12 gauge wires fit in 3 inch EMT?', '266 THHN conductors of 12 AWG at the 40 % fill limit of 3.538 sq in, counting neutrals and grounds.'),
  ('How many 10 AWG wires fit in 3 inch EMT?', '167 THHN conductors of 10 AWG (0.0211 sq in each) fit at the 40 % limit.'),
  ('How many 8 AWG wires fit in 3 inch EMT?', '96 THHN conductors of 8 AWG fit in 3 inch EMT.'),
  ('Do grounds count toward 3 inch EMT fill?', 'Yes. Equipment grounding conductors count at their actual area under Chapter 9 Note 3.'),
  ('Can I fill a 3 inch EMT nipple more than 40 %?', 'A nipple of 24 inches or less may be filled to 60 % (5.308 sq in) under Chapter 9, Table 1, Note 4.')]}
RELATED_GUIDES = {p: [(SLUG, 'How many wires fit in 3 inch EMT')] for p in ('/2-emt-conduit-fill/', '/conduit-fill-calculator/', '/emt-conduit-fill-chart/')}

import core as _core
_core.SEO_TITLES['/blog/how-many-wires-in-3-inch-emt/'] = 'How Many Wires Fit in 3 Inch EMT? Counts by AWG'
