"""Post 36 (run 2026-12-08)."""
import json, os
from core import table
from posts5 import L, sources

NEW_POSTS = [
 ('how-many-12-awg-wires-in-1-2-emt', 'How Many 12 AWG Wires Fit in 1/2 Inch EMT? Counts and Worked Examples',
  'How many 12 AWG THHN wires fit in 1/2 inch EMT? 9 at the NEC 40% fill limit. Worked math, mixed-size examples, grounds, derating and when to go up to 3/4 EMT.', '2026-12-08'),
]
_E = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'electrical.json')))
_C = _E['conduit']['EMT']['1/2']
_A = _E['wire_area']['THHN']


def _fill(n):
    return f'{n / _C["area"] * 100:.1f} %'


def bodies():
    a40 = _C['a40']
    rows = []
    for w in ('14', '12', '10', '8'):
        n = int(a40 / _A[w] + 1e-9)
        rows.append((f'{w} AWG THHN', f'{_A[w]:.4f}', str(n), f'{n * _A[w]:.4f}', _fill(n * _A[w])))
    cnt = table(['Wire', 'Area each (sq in)', 'Max in 1/2 EMT', 'Total area (sq in)', 'Fill of 0.304'], rows)
    ex1 = 6 * _A['12'] + _A['12']
    ex2 = 3 * _A['12'] + 2 * _A['10'] + _A['12']
    ex3 = 2 * _A['12'] + _A['12']
    ex4 = 3 * _A['10'] + _A['10']
    mix = table(['Pull', 'Conductors', 'Total area (sq in)', 'Fits 0.122?'], [
        ('Three 2-wire 120 V circuits (hot + neutral each) plus one ground', '7 \u00d7 12 AWG', f'{ex1:.4f}', 'Yes (7 wires)'),
        ('Four 12 AWG (incl. ground) plus two 10 AWG', '4 \u00d7 12 AWG + 2 \u00d7 10 AWG (6 wires)', f'{ex2:.4f}', 'Yes' if ex2 <= a40 else 'No'),
        ('One 20 A 120 V circuit', '2 \u00d7 12 AWG + 12 AWG ground', f'{ex3:.4f}', 'Yes'),
        ('Three 10 AWG plus a 10 AWG ground', '4 \u00d7 10 AWG', f'{ex4:.4f}', 'Yes' if ex4 <= a40 else 'No')])
    return {'how-many-12-awg-wires-in-1-2-emt': f'''
<p class="lead">The short answer: 9 conductors of 12 AWG THHN fit in 1/2 inch EMT at the NEC 40 % fill limit. That count includes neutrals and equipment grounds. The tenth wire pushes the fill past 0.122 sq in, so you step up to 3/4 inch EMT.</p>
<h2>The math behind the number 9</h2>
<p>Three ingredients from NEC Chapter 9 give the result. Table 4 lists the internal area of 1/2 inch EMT as 0.304 sq in. Table 1 allows 40 % of that area when a raceway holds three or more conductors, which is 0.304 \u00d7 0.40 = 0.122 sq in. Table 5 gives the area of one 12 AWG THHN conductor as 0.0133 sq in. Divide: 0.122 \u00f7 0.0133 = 9.17, so 9 wires. Nine wires occupy 0.1197 sq in, or 39.4 % of the tube. Ten wires would need 0.133 sq in, which is 43.8 %.</p>
<p>NEC Chapter 9 Note 7 lets you round up when the result has a fraction of 0.8 or more and all conductors are the same size. At 9.17 the fraction is far below 0.8, so you round down. You can run the same numbers on our {L('/1-2-emt-conduit-fill/', '1/2 EMT conduit fill page')} or with the {L('/conduit-fill-calculator/', 'conduit fill calculator')}.</p>
<h2>Maximum THHN counts in 1/2 inch EMT</h2>
{cnt}
<p>These counts apply only when every conductor is the same size and insulation. Each one comes from dividing 0.122 sq in by the Table 5 area and rounding down. With one conductor the limit is 53 % and with two it is 31 %, which is why a pair of large wires can fail even though the tube looks empty.</p>
<h2>Count every conductor, including grounds</h2>
<p>Equipment grounding and bonding conductors count toward fill at their real dimensions (Chapter 9, Note 3). A common branch circuit run is two 12 AWG circuit conductors plus a 12 AWG ground, which is already 3 of your 9 slots. A 3-wire multiwire circuit with a ground uses 4. That is why the practical answer for "how many circuits fit" is lower than 9.</p>
<h2>Worked examples with mixed sizes</h2>
{mix}
<p>For mixed sizes, add the Table 5 areas of every conductor and compare the total with 0.122 sq in. Our {L('/blog/conduit-fill-40-percent-rule/', 'guide to the 40 percent rule')} walks through that method, and the {L('/blog/how-many-wires-in-3-4-emt/', '3/4 inch EMT guide')} shows the same steps for the next size up.</p>
<h2>Fill is only half the story: derating</h2>
<p>Passing the fill test does not make nine loaded wires safe. When more than three current-carrying conductors share a raceway, the ampacity adjustment factors in NEC 310.15 apply: 80 % for 4 to 6 conductors and 70 % for 7 to 9. A neutral that carries only the unbalanced current may not count, and grounds never count. Because of this, most electricians keep 1/2 inch EMT to two circuits at most. Read our {L('/blog/ampacity-derating-bundled-conductors/', 'bundled conductor derating guide')} and check the numbers on the {L('/wire-ampacity-chart/', 'wire ampacity chart')}.</p>
<h2>Practical tips for pulling in 1/2 inch EMT</h2>
<ul>
<li>Tight pulls: a pull close to the limit with two or three bends is hard, and Table 1 itself notes that a larger conduit or less fill should be considered for difficult pulls.</li>
<li>Nipples of 24 inches or less between boxes may be filled to 60 % (Chapter 9, Note 4): 0.182 sq in for 1/2 EMT, enough for 13 wires of 12 AWG.</li>
<li>Stranded THHN is the area used above. Solid wire or other insulation types (XHHW, THW) have different Table 5 areas, so recalculate.</li>
<li>When in doubt, go up one trade size. 3/4 EMT holds 16 wires of 12 AWG, almost double.</li>
</ul>
<h2>When 1/2 inch EMT is the wrong choice</h2>
<p>Large feeders, three or more circuits, and long runs with several bends all call for 3/4 inch or 1 inch. Use the {L('/emt-conduit-fill-chart/', 'EMT conduit fill chart')} to compare sizes side by side, and remember that local amendments and your inspector decide what is acceptable on your job.</p>
{sources([('https://wiresizing.com/conduit-fill/emt/1-2-inch/', 'WireSizing: 1/2 inch EMT conduit fill (Table 4 areas, Note 7)'), ('https://www.tsaielectro.com/nec-300-raceway-conduit-fill/', 'Tsai Electro: NEC Article 300 and raceway fill, worked example of nine 12 AWG in 1/2 EMT'), ('https://www.lorisweb.com/CMGT235/DIS26/Chapter%209%20NEC%202017.pdf', 'NEC 2017 Chapter 9 Tables (Table 1 fill percentages and informational notes)')])}
'''}

FAQS = {
 'how-many-12-awg-wires-in-1-2-emt': [
  ('How many 12 gauge wires fit in 1/2 inch EMT?', '9 THHN conductors of 12 AWG, counting neutrals and grounds, at the 40 % fill limit of 0.122 sq in.'),
  ('Do ground wires count toward conduit fill?', 'Yes. Equipment grounding and bonding conductors count at their actual dimensions under Chapter 9 Note 3.'),
  ('How many 12 AWG wires fit in a 1/2 inch EMT nipple?', 'A nipple of 24 inches or less may be filled to 60 % (0.182 sq in), which holds 13 conductors of 12 AWG.'),
  ('Can I put 9 wires in 1/2 EMT and load them all?', 'Fill allows 9, but with more than three current-carrying conductors the NEC 310.15 adjustment factors reduce ampacity: 80 % for 4 to 6, 70 % for 7 to 9.'),
  ('What if the wires are different sizes?', 'Add the Table 5 area of every conductor and make sure the total stays at or below 0.122 sq in.')],
}
RELATED_GUIDES = {
 '/1-2-emt-conduit-fill/': [('how-many-12-awg-wires-in-1-2-emt', 'How many 12 AWG wires fit in 1/2 inch EMT')],
 '/conduit-fill-calculator/': [('how-many-12-awg-wires-in-1-2-emt', 'How many 12 AWG wires fit in 1/2 inch EMT')],
 '/emt-conduit-fill-chart/': [('how-many-12-awg-wires-in-1-2-emt', 'How many 12 AWG wires fit in 1/2 inch EMT')],
}
