"""Post 48 (run 2026-12-20)."""
from core import table
from posts5 import L, sources
import pages_hvac as H

SLUG = 'r134a-pressure-chart-high-side-low-side'
NEW_POSTS = [
 (SLUG, 'R-134a Pressure Chart: High Side and Low Side Pressures',
  'R-134a high side and low side pressure chart by temperature in psig, how to use it with gauges on a car, fridge or chiller, and what abnormal readings suggest.', '2026-12-20'),
]
R = H.BY['r134a']


def p(F):
    return H.pf(R, F, 0)


def bodies():
    low = table(['Evaporator saturation (\u00b0F)', 'R-134a low side (psig)'], [(str(F), f'{p(F):.1f}') for F in (0, 10, 20, 25, 30, 32, 35, 40, 45, 50)])
    high = table(['Condenser saturation (\u00b0F)', 'R-134a high side (psig)'], [(str(F), f'{p(F):.1f}') for F in (100, 110, 120, 130, 140, 150)])
    amb = table(['Ambient temp (\u00b0F)', 'Static pressure, system off and equalized (psig)'], [(str(a), f'{p(a):.0f}') for a in (60, 70, 80, 90, 100)])
    return {SLUG: f'''
<p class="lead">There is no single correct R-134a pressure. A coil boiling at 40 \u00b0F reads about {p(40):.0f} psig on the low side, and a condenser at 120 \u00b0F reads about {p(120):.0f} psig on the high side. The tables below give the saturation pressure for each temperature so you can read your own gauges against them.</p>
<h2>How the low side and high side relate to temperature</h2>
<p>R-134a is a single-component refrigerant, so each pressure matches exactly one saturation temperature. The low side gauge tells you the evaporator boiling temperature and the high side gauge tells you the condensing temperature. Both numbers come from the {L('/r134a-pt-chart/', 'R-134a PT chart')}. If you are new to the method, start with the {L('/blog/how-to-read-a-pt-chart/', 'guide to reading a PT chart')}.</p>
<h2>R-134a low side pressure chart</h2>
{low}
<p>At 32 \u00b0F the pressure is {p(32):.1f} psig. A coil held below that temperature will frost, which is why a suction reading near {p(32):.0f} psig on an air conditioner deserves a look at airflow and charge. Refrigerators and freezers run lower on purpose: a freezer evaporator near 0 \u00b0F sits around {p(0):.1f} psig.</p>
<h2>R-134a high side pressure chart</h2>
{high}
<p>The condensing temperature is always above the air or water that cools the condenser. How far above depends on the condenser size, airflow and charge, so the manufacturer's data is the real target. Use the table to convert whatever you measure into a condensing temperature.</p>
<h2>Static pressure by ambient temperature</h2>
<p>With the system off long enough to equalize, both gauges read the saturation pressure of the surrounding temperature, as long as some liquid refrigerant is present.</p>
{amb}
<p>If a static reading is far below the value for the ambient temperature, the system has lost much of its charge. If it is far above, suspect air or another refrigerant in the system; see {L('/blog/non-condensables-high-standing-pressure/', 'non-condensables and high standing pressure')}.</p>
<h2>Using the chart step by step</h2>
<ol>
<li>Run the system 10 to 15 minutes so pressures settle.</li>
<li>Read low side psig and look up the evaporator saturation temperature.</li>
<li>Read high side psig and look up the condensing temperature.</li>
<li>Measure suction line temperature and compute superheat with the {L('/superheat-calculator/', 'superheat calculator')}.</li>
<li>Measure liquid line temperature and compute subcooling with the {L('/subcooling-calculator/', 'subcooling calculator')}.</li>
<li>Compare the results to the equipment's published targets. Pressure alone cannot confirm the charge.</li>
</ol>
<h2>What abnormal readings suggest</h2>
<ul>
<li><strong>Both sides low:</strong> low charge or a restriction, or low airflow across the evaporator.</li>
<li><strong>Low side high, high side low:</strong> a compressor that is not pumping well.</li>
<li><strong>Both sides high:</strong> overcharge, a dirty or blocked condenser, a failed condenser fan, or non-condensables.</li>
<li><strong>Low side very low, high side normal or high:</strong> a restriction at the metering device or filter drier.</li>
</ul>
<p>These are diagnostic hints, not proof. Confirm with superheat, subcooling and temperature split.</p>
<h2>Cars, fridges and chillers</h2>
<p>R-134a is used in many older vehicle air conditioners, household refrigerators and some chillers. The PT relationship above is the same in every one of them. What differs is the target: a car system is designed around its own service manual values, and a refrigerator runs far colder than an air conditioner. Use this chart for the conversion and the equipment label for the target.</p>
<h2>Legal note for servicing</h2>
<p>EPA requires Section 609 certification and approved recovery equipment for anyone who services vehicle air conditioners for payment, and venting refrigerant is prohibited. EPA also says its 2023 rule restricts HFC-134a in newly made light-duty vehicles from model year 2025, while existing vehicles can still be serviced with it. For other equipment, compare with the {L('/r22-pt-chart/', 'R-22')} and {L('/r410a-pt-chart/', 'R-410A')} charts; their pressures are very different.</p>
<p>{H.source_para(R)}</p>
{sources([('https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing', 'US EPA: Regulatory Requirements for MVAC System Servicing')])}
'''}

FAQS = {SLUG: [
  ('What should the low side pressure be on R-134a?', f'It depends on evaporator temperature: about {p(30):.0f} psig at 30 \u00b0F, {p(40):.0f} psig at 40 \u00b0F and {p(45):.0f} psig at 45 \u00b0F saturation.'),
  ('What should the high side pressure be on R-134a?', f'It depends on condensing temperature: about {p(110):.0f} psig at 110 \u00b0F, {p(120):.0f} psig at 120 \u00b0F and {p(130):.0f} psig at 130 \u00b0F.'),
  ('What is the static pressure of R-134a at 80 \u00b0F?', f'About {p(80):.0f} psig when the system is off, equalized and contains liquid refrigerant.'),
  ('Can I charge by pressure alone?', 'No. Use superheat or subcooling per the manufacturer, since pressure changes with load, airflow and outdoor temperature.'),
  ('Do I need certification to service an R-134a car air conditioner?', 'Per EPA, anyone servicing a vehicle air conditioner for payment or bartering must be Section 609 certified and use approved equipment.')]}
RELATED_GUIDES = {p_: [(SLUG, 'R-134a high side and low side pressures')] for p_ in ('/r134a-pt-chart/', '/superheat-calculator/')}
