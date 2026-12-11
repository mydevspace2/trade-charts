"""Post 39 (run 2026-12-11)."""
import json, os
from core import table
from posts5 import L, sources

SLUG = 'how-many-wires-in-1-1-2-inch-emt'
NEW_POSTS = [
 (SLUG, 'How Many Wires Fit in 1-1/2 Inch EMT? Counts for 14 AWG to 4/0',
  'How many wires fit in 1-1/2 inch EMT? 61 of 12 AWG THHN, 38 of 10 AWG, 22 of 8 AWG at the 40% NEC fill limit. Full table, mixed-size examples and nipples.', '2026-12-11'),
]
_E = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'electrical.json')))
_C = _E['conduit']['EMT']['1-1/2']
_A = _E['wire_area']['THHN']


def bodies():
    a40 = _C['a40']
    rows = []
    for w in ('14', '12', '10', '8', '6', '4', '3', '2', '1', '1/0', '2/0', '3/0', '4/0'):
        n = int(a40 / _A[w] + 1e-9)
        rows.append((f'{w} AWG THHN', f'{_A[w]:.4f}', str(n), f'{n * _A[w]:.4f}', f'{n * _A[w] / _C["area"] * 100:.1f} %'))
    cnt = table(['Wire', 'Area each (sq in)', 'Max in 1-1/2 inch EMT', 'Total area (sq in)', 'Fill of 2.036'], rows)
    e1 = 12 * _A['12'] + 4 * _A['10']
    e2 = 30 * _A['12'] + 8 * _A['10'] + 6 * _A['8']
    e3 = 8 * _A['6'] + 2 * _A['8']
    e4 = 4 * _A['1/0']
    e5 = 4 * _A['1/0'] + _A['6']
    def ok(x): return 'Yes' if x <= a40 else 'No'
    mix = table(['Pull', 'Conductors', 'Total area (sq in)', 'Fits 0.814?'], [
        ('Four 20 A circuits in 12 AWG with 10 AWG grounds', '12 \u00d7 12 AWG + 4 \u00d7 10 AWG', f'{e1:.4f}', ok(e1)),
        ('Mixed bundle of 44 wires', '30 \u00d7 12 + 8 \u00d7 10 + 6 \u00d7 8 AWG', f'{e2:.4f}', ok(e2)),
        ('Eight 6 AWG plus two 8 AWG grounds', '8 \u00d7 6 AWG + 2 \u00d7 8 AWG', f'{e3:.4f}', ok(e3)),
        ('Four 1/0 AWG, no ground in the pipe', '4 \u00d7 1/0 AWG', f'{e4:.4f}', ok(e4)),
        ('Four 1/0 AWG plus a 6 AWG ground', '4 \u00d7 1/0 AWG + 1 \u00d7 6 AWG', f'{e5:.4f}', ok(e5))])
    n60 = int(_C['area'] * 0.6 / _A['12'] + 1e-9)
    return {SLUG: f'''
<p class="lead">At the NEC 40 % fill limit, 1-1/2 inch EMT holds 61 conductors of 12 AWG THHN, 83 of 14 AWG, 38 of 10 AWG, 22 of 8 AWG and 16 of 6 AWG. Those counts include neutrals and grounds, and they assume every wire is the same size and insulation.</p>
<h2>How the count is calculated</h2>
<p>NEC Chapter 9 Table 4 gives the internal area of 1-1/2 inch EMT as 2.036 sq in. Table 1 limits fill to 40 % when three or more conductors share the raceway, so the usable area is 2.036 \u00d7 0.40 = 0.814 sq in. Table 5 lists one 12 AWG THHN conductor at 0.0133 sq in, and 0.814 \u00f7 0.0133 = 61.2, so 61 wires. The same division for each wire size produces the table below. You can check any size with the {L('/1-1-2-emt-conduit-fill/', '1-1/2 inch EMT conduit fill page')} or the {L('/conduit-fill-calculator/', 'conduit fill calculator')}.</p>
<h2>Maximum THHN counts in 1-1/2 inch EMT</h2>
{cnt}
<p>Each count is the 0.814 sq in limit divided by the Table 5 area, rounded down. Note 7 of Chapter 9 allows rounding up only when the fraction is 0.8 or more and all conductors match, so 83.9 for 14 AWG may be counted as 84 when the run is all one size. Where only one or two conductors are installed, the limits change to 53 % (0.793 sq in) and 31 % (0.464 sq in).</p>
<h2>Worked examples with mixed sizes</h2>
{mix}
<p>For mixed sizes, add each conductor's Table 5 area and compare the sum with 0.814 sq in. Equipment grounds count too (Chapter 9, Note 3). The last two rows show how a small ground eats margin: four 1/0 AWG conductors total 0.7420 sq in and fit, but adding a 6 AWG ground brings the total to 0.7927, still inside 0.814, so check each case by adding areas. The {L('/blog/conduit-fill-40-percent-rule/', 'guide to the 40 percent rule')} explains the method step by step, and the {L('/blog/how-many-wires-in-1-1-4-inch-emt/', '1-1/4 inch EMT guide')} and {L('/blog/how-many-wires-in-1-inch-emt/', '1 inch EMT guide')} cover the smaller trade sizes.</p>
<h2>Short nipples can be filled to 60 %</h2>
<p>A piece of tubing 24 inches or less between boxes or enclosures may be filled to 60 % under Chapter 9, Table 1, Note 4. For 1-1/2 inch EMT that is 1.222 sq in, or {n60} conductors of 12 AWG THHN. Nipples are exempt from the ampacity adjustment, so they are a handy way to carry many conductors between two adjacent enclosures.</p>
<h2>Fill is not the same as ampacity</h2>
<p>Once more than three current-carrying conductors share a raceway, NEC 310.15 adjustment factors apply: 80 % for 4 to 6, 70 % for 7 to 9 and 50 % for 10 to 20 conductors. A 1-1/2 inch EMT with 61 loaded 12 AWG wires would carry far less than the wire table suggests. Grounds do not count as current-carrying, but they do take space. See our {L('/blog/ampacity-derating-bundled-conductors/', 'bundled conductor derating guide')} and verify numbers on the {L('/wire-ampacity-chart/', 'wire ampacity chart')}.</p>
<h2>Different insulation changes the answer</h2>
<p>The table above is for THHN or THWN. Other insulation types have different Table 5 areas, so recalculate from the conductor's own area rather than reusing these counts.</p>
<h2>When to move up to 2 inch</h2>
<ul>
<li>You are within one or two wires of the limit and the run has bends, which makes pulling hard (Table 1 itself suggests a larger raceway for difficult pulls).</li>
<li>You may add circuits later. Pulling extra conductors into an existing tube is far cheaper if the tube has room.</li>
<li>Feeders where the ground leaves little margin, as in the 1/0 AWG example above. Compare sizes on the {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')}.</li>
</ul>
<p>Your local inspector and any local amendments decide what is acceptable on your job.</p>
{sources([('https://wiresizing.com/conduit-fill/emt/1-1-2-inch/', 'WireSizing: 1-1/2 inch EMT conduit fill (Table 4 and 5 areas)'), ('https://www.lorisweb.com/CMGT235/DIS26/Chapter%209%20NEC%202017.pdf', 'NEC 2017 Chapter 9 Tables (Table 1 fill percentages and notes)')])}
'''}

FAQS = {SLUG: [
  ('How many 12 gauge wires fit in 1-1/2 inch EMT?', '61 THHN conductors of 12 AWG at the 40 % fill limit of 0.814 sq in, counting neutrals and grounds.'),
  ('How many 10 AWG wires fit in 1-1/2 inch EMT?', '38 THHN conductors of 10 AWG (0.0211 sq in each) fit at the 40 % limit.'),
  ('How many 8 AWG wires fit in 1-1/2 inch EMT?', '22 THHN conductors of 8 AWG fit in 1-1/2 inch EMT.'),
  ('Do grounds count toward 1-1/2 inch EMT fill?', 'Yes. Equipment grounding conductors count at their actual area under Chapter 9 Note 3.'),
  ('Can I fill a 1-1/2 inch EMT nipple more than 40 %?', 'A nipple of 24 inches or less may be filled to 60 % (1.222 sq in) under Chapter 9, Table 1, Note 4.')]}
RELATED_GUIDES = {p: [(SLUG, 'How many wires fit in 1-1/2 inch EMT')] for p in ('/1-1-2-emt-conduit-fill/', '/conduit-fill-calculator/', '/emt-conduit-fill-chart/')}

import core as _core
_core.SEO_TITLES['/blog/how-many-wires-in-1-1-2-inch-emt/'] = 'How Many Wires Fit in 1-1/2 Inch EMT? Counts by AWG'
