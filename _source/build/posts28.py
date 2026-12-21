"""Post 49 (run 2026-12-21)."""
from core import table
from posts5 import L, sources
import pages_hvac as H

SLUG = 'r410a-pressure-chart-high-side-low-side'
NEW_POSTS = [
 (SLUG, 'R-410A Pressure Chart: High Side and Low Side Pressures',
  'R-410A high side and low side pressure chart by temperature in psig, static pressures by ambient, and how to use gauges step by step.', '2026-12-21'),
]
R = H.BY['r410a']


def p(F):
    return H.pf(R, F, 0)


def bodies():
    low = table(['Evaporator saturation (\u00b0F)', 'R-410A low side (psig)'], [(str(F), f'{p(F):.1f}') for F in (30, 35, 40, 45, 50)])
    high = table(['Condenser saturation (\u00b0F)', 'R-410A high side (psig)'], [(str(F), f'{p(F):.1f}') for F in (90, 100, 110, 120, 130, 140)])
    amb = table(['Ambient temp (\u00b0F)', 'Static pressure, system off and equalized (psig)'], [(str(a), f'{p(a):.0f}') for a in (60, 70, 80, 90, 100)])
    return {SLUG: f'''
<p class="lead">R-410A runs at much higher pressure than R-22 or R-134a. A coil boiling at 40 \u00b0F reads about {p(40):.0f} psig on the low side, and a condenser at 120 \u00b0F reads about {p(120):.0f} psig on the high side. The tables below convert gauge readings into saturation temperatures.</p>
<h2>How the low side and high side relate to temperature</h2>
<p>The low side gauge shows the evaporator saturation pressure and the high side gauge shows the condensing pressure. Each converts to a temperature on the {L('/r410a-pt-chart/', 'R-410A PT chart')}. R-410A is a blend of two refrigerants with very little glide, so one pressure is for practical purposes one temperature. New to the method? Read the {L('/blog/how-to-read-a-pt-chart/', 'guide to reading a PT chart')} first.</p>
<h2>R-410A low side pressure chart</h2>
{low}
<p>A residential air conditioner usually has an evaporator saturation temperature in the 40s \u00b0F, which is the {p(40):.0f} to {p(45):.0f} psig range above. Treat that as a conversion, not a target: the right value depends on indoor airflow, humidity, load and the manufacturer's data. An evaporator at 32 \u00b0F reads {p(32):.0f} psig and will start to ice.</p>
<h2>R-410A high side pressure chart</h2>
{high}
<p>Condensing temperature sits above the outdoor air temperature by an amount that depends on the condenser size and efficiency. Many manufacturers publish the expected difference in the installation manual; use that instead of a rule of thumb.</p>
<h2>Static pressure by ambient temperature</h2>
<p>With the system off long enough to equalize, both gauges read the saturation pressure of the surrounding temperature, provided liquid refrigerant is present in the system.</p>
{amb}
<p>A static reading well below the table value points to a major loss of charge. A reading far above it suggests contamination; see {L('/blog/non-condensables-high-standing-pressure/', 'non-condensables and high standing pressure')}.</p>
<h2>Using the chart step by step</h2>
<ol>
<li>Run the system 10 to 15 minutes so pressures settle.</li>
<li>Read the low side psig and look up the evaporator saturation temperature.</li>
<li>Read the high side psig and look up the condensing temperature.</li>
<li>Measure suction line temperature near the service valve and compute superheat with the {L('/superheat-calculator/', 'superheat calculator')}.</li>
<li>Measure liquid line temperature and compute subcooling with the {L('/subcooling-calculator/', 'subcooling calculator')}.</li>
<li>Compare the results with the nameplate or installation manual. Pressure alone cannot confirm the charge.</li>
</ol>
<h2>What abnormal readings suggest</h2>
<ul>
<li><strong>Both sides low:</strong> low charge, a restriction, or poor evaporator airflow.</li>
<li><strong>Low side high, high side low:</strong> a compressor that is not pumping well.</li>
<li><strong>Both sides high:</strong> overcharge, a dirty condenser, a failed condenser fan, or non-condensables.</li>
<li><strong>Low side very low, high side normal or high:</strong> a metering device or filter drier restriction.</li>
</ul>
<p>These are hints only. Confirm with superheat, subcooling and the temperature split across the coil.</p>
<h2>Safety and legal notes</h2>
<p>R-410A pressures can be about 60 percent higher than R-22 at the same temperature, so use gauges, hoses and recovery cylinders rated for it. Compare the {L('/r22-pt-chart/', 'R-22 chart')} to see the difference. EPA states that anyone purchasing refrigerant for a stationary appliance or handling refrigerants must be Section 608 certified, that refrigerant must be recovered with certified equipment before servicing or disposal, and that the Clean Air Act prohibits knowingly venting refrigerant, HFCs included. If you work on newer equipment charged with {L('/r454b-pt-chart/', 'R-454B')}, use its own chart; it is not interchangeable.</p>
<p>{H.source_para(R)}</p>
{sources([('https://www.epa.gov/section608/revised-section-608-refrigerant-management-regulations', 'US EPA: Section 608 Refrigerant Management Regulations')])}
'''}

FAQS = {SLUG: [
  ('What should the low side pressure be on R-410A?', f'It depends on evaporator temperature: about {p(35):.0f} psig at 35 \u00b0F, {p(40):.0f} psig at 40 \u00b0F and {p(45):.0f} psig at 45 \u00b0F saturation.'),
  ('What should the high side pressure be on R-410A?', f'It depends on condensing temperature: about {p(100):.0f} psig at 100 \u00b0F, {p(110):.0f} psig at 110 \u00b0F and {p(120):.0f} psig at 120 \u00b0F.'),
  ('What is the static pressure of R-410A at 75 \u00b0F?', f'About {p(75):.0f} psig when the system is off, equalized and contains liquid refrigerant.'),
  ('Can I charge an R-410A system by pressure alone?', 'No. Use superheat or subcooling as the manufacturer specifies, since pressure shifts with load, airflow and outdoor temperature.'),
  ('Do I need certification to buy and handle R-410A?', 'Per EPA, anyone purchasing refrigerant for a stationary appliance or handling refrigerants must be Section 608 certified.')]}
RELATED_GUIDES = {p_: [(SLUG, 'R-410A high side and low side pressures')] for p_ in ('/r410a-pt-chart/', '/superheat-calculator/')}
