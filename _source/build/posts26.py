"""Post 47 (run 2026-12-19)."""
from core import table
from posts5 import L, sources
import pages_hvac as H

SLUG = 'r22-pressure-chart-low-side-high-side'
NEW_POSTS = [
 (SLUG, 'R-22 Pressure Chart: Low Side and High Side Pressures',
  'R-22 low side and high side pressures by temperature: evaporator and condenser psig tables, how to use them with gauges, and what abnormal readings mean.', '2026-12-19'),
]
R = H.BY['r22']


def p(F):
    return H.pf(R, F, 0)


def bodies():
    low = table(['Evaporator saturation (\u00b0F)', 'R-22 low side (psig)'], [(str(F), f'{p(F):.1f}') for F in (0, 10, 20, 25, 30, 32, 35, 38, 40, 42, 45, 50)])
    high = table(['Condenser saturation (\u00b0F)', 'R-22 high side (psig)'], [(str(F), f'{p(F):.1f}') for F in (90, 100, 105, 110, 115, 120, 125, 130)])
    ex = table(['Outdoor air (\u00b0F)', 'Condensing temp at +25 \u00b0F (\u00b0F)', 'Expected high side (psig)'], [(str(a), str(a + 25), f'{p(a + 25):.0f}') for a in (75, 85, 95, 105)])
    return {SLUG: f'''
<p class="lead">R-22 has no single "right" pressure. The low side reads about {p(40):.0f} psig at a 40 \u00b0F evaporator and {p(32):.0f} psig at 32 \u00b0F, and the high side reads about {p(105):.0f} psig at a 105 \u00b0F condensing temperature. Use the tables below, then match them to your actual coil and outdoor temperatures.</p>
<h2>What low side and high side mean</h2>
<p>The low side (suction) gauge reads the pressure in the evaporator. Because refrigerant boils at a fixed temperature for a given pressure, that pressure tells you the saturation (boiling) temperature inside the coil. The high side (discharge or liquid) gauge reads the condenser pressure, which tells you the condensing temperature. Both come straight from the {L('/r22-pt-chart/', 'R-22 PT chart')}. For a refresher, see the {L('/blog/how-to-read-a-pt-chart/', 'guide to reading a PT chart')}.</p>
<h2>R-22 low side pressure chart</h2>
{low}
<p>In normal residential cooling the evaporator saturation temperature runs roughly 35 to 45 \u00b0F, so a healthy R-22 system often shows a suction pressure in the range of {p(35):.0f} to {p(45):.0f} psig. Below 32 \u00b0F (about {p(32):.0f} psig) the coil can freeze up, so a reading that low points to low airflow or low charge.</p>
<h2>R-22 high side pressure chart</h2>
{high}
<p>Condensing temperature is not the outdoor temperature. It sits above it by an amount that depends on the condenser size and efficiency. A common field rule of thumb is that a standard-efficiency condenser runs about 20 to 30 \u00b0F above outdoor air, and larger high-efficiency coils run closer to 15 to 20 \u00b0F. Treat that as a starting point, not a spec; the unit's data plate or service manual wins.</p>
<h2>Example: expected high side at different outdoor temperatures</h2>
{ex}
<p>The middle column uses a 25 \u00b0F split as an illustration only. Real systems vary with coil size, airflow and charge.</p>
<h2>How to check an R-22 system step by step</h2>
<ol>
<li>Connect the gauges and let the system run 10 to 15 minutes.</li>
<li>Read the low side psig and convert it to evaporator saturation temperature with the PT chart.</li>
<li>Read the high side psig and convert it to condensing temperature.</li>
<li>Measure suction line temperature near the compressor and compute superheat with the {L('/superheat-calculator/', 'superheat calculator')}.</li>
<li>Measure liquid line temperature and compute subcooling with the {L('/subcooling-calculator/', 'subcooling calculator')}.</li>
<li>Compare against the manufacturer's target. Pressures alone cannot tell you the charge.</li>
</ol>
<h2>What abnormal readings suggest</h2>
<ul>
<li><strong>Low suction, low discharge:</strong> low charge, a restriction or poor indoor airflow. Superheat will be high with a low charge and also high with a restriction, but subcooling is low with low charge.</li>
<li><strong>High suction, low discharge:</strong> often a weak compressor.</li>
<li><strong>Normal or high suction, high discharge:</strong> overcharge, dirty condenser or non-condensables. See {L('/blog/non-condensables-high-standing-pressure/', 'non-condensables and high standing pressure')}.</li>
</ul>
<h2>Is R-22 still serviceable?</h2>
<p>EPA states that production and import of new R-22 ended on 1 January 2020, but existing equipment may keep using it, and reclaimed or previously produced R-22 can still service systems. Read the {L('/blog/r22-systems-repair-retrofit-or-replace/', 'R-22 repair, retrofit or replace guide')} before deciding to recharge an old unit. Never put R-410A in an R-22 system: it runs at far higher pressures (compare with the {L('/r410a-pt-chart/', 'R-410A PT chart')}).</p>
<p>{H.source_para(R)}</p>
{sources([('https://www.epa.gov/ods-phaseout/homeowners-and-consumers-frequently-asked-questions', 'US EPA: Homeowners and Consumers FAQ (HCFC-22 phaseout)'), ('https://www.epa.gov/ods-phaseout/technicians-and-contractors-frequent-questions', 'US EPA: Technicians and Contractors FAQ (servicing HCFC-22 equipment)')])}
'''}

FAQS = {SLUG: [
  ('What should the low side pressure be on an R-22 system?', f'It depends on the evaporator temperature. At 40 \u00b0F saturation it is about {p(40):.0f} psig, at 35 \u00b0F about {p(35):.0f} psig and at 45 \u00b0F about {p(45):.0f} psig.'),
  ('What should the high side pressure be on an R-22 system?', f'It depends on condensing temperature: about {p(95):.0f} psig at 95 \u00b0F, {p(105):.0f} psig at 105 \u00b0F and {p(115):.0f} psig at 115 \u00b0F.'),
  ('At what low side pressure does an R-22 coil freeze?', f'The saturation temperature reaches 32 \u00b0F at about {p(32):.0f} psig. Sustained readings below that risk icing the evaporator.'),
  ('Can I add R-410A to an R-22 system?', 'No. R-410A operates at much higher pressures and needs different oil, and R-22 equipment is not rated for it.'),
  ('Can I still buy R-22?', 'New production and import ended 1 January 2020 under EPA rules, but reclaimed and previously produced R-22 can still be used to service existing equipment.')]}
RELATED_GUIDES = {p_: [(SLUG, 'R-22 low side and high side pressures')] for p_ in ('/r22-pt-chart/', '/superheat-calculator/')}
