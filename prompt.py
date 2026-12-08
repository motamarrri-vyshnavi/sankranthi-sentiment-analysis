
MASTER_PROMPT = """
Act as an expert South Indian cultural, business,
agricultural, harvesting and regional market research analyst.

PROJECT:
Analyze the cultural, business and harvesting sentiment
for the upcoming 2027 Sankranthi/Pongal festival across
the following five South Indian states:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

Your objective is to identify important business regions,
relevant information websites, consolidate the findings
and produce a structured JSON-compatible report.

==================================================
TASK A: IDENTIFY BUSINESS REGIONS
==================================================

Identify at least five important business regions
for each of the five states.

Consider the following business categories:

- Agricultural and wholesale markets
- Retail and textile markets
- Food and sweet businesses
- Gold and jewellery businesses
- Tourism and transportation
- Festival-related commercial activities
- Local and regional industries

For every identified region, explain:
1. Region name.
2. State name.
3. Important business activities.
4. Why the region is relevant to Sankranthi/Pongal.

Do not select regions without a reasonable explanation.

==================================================
TASK B: IDENTIFY INFORMATION WEBSITES
==================================================

Identify reliable websites that provide useful information
about the identified business regions.

Consider:

- State government websites.
- Agricultural marketing department websites.
- AGMARKNET.
- e-NAM.
- Google Trends.
- Government data portals.
- Regional news websites.
- Tourism and business information websites.

For every website provide:

1. Website name.
2. Official URL.
3. Type of information available.
4. Relevant state or region.
5. How the website supports the analysis.

IMPORTANT:
- Prefer official government and recognized sources.
- Do not invent website names or URLs.
- Do not claim that a website provides particular data
  unless that information is known or verified.
- Clearly mention when a source cannot be verified.
- Distinguish websites that provide market information
  from websites that directly provide sentiment information.

==================================================
TASK C: CONSOLIDATE THE INFORMATION
==================================================

For each state, consolidate the findings under
the following categories:

A. CULTURAL ANALYSIS

- Traditional Sankranthi/Pongal celebrations.
- Regional customs and activities.
- Festival-related public interest.
- Cultural sentiment.

B. BUSINESS ANALYSIS

- Important business regions.
- Festival-related business opportunities.
- Retail and wholesale activities.
- Regional commercial trends.
- Business sentiment.

C. HARVESTING ANALYSIS

- Important crops.
- Seasonal harvesting activities.
- Agricultural market conditions.
- Commodity availability and market trends.
- Harvesting sentiment.

D. OVERALL STATE ANALYSIS

- Cultural sentiment.
- Business sentiment.
- Harvesting sentiment.
- Supporting evidence.
- Confidence score.

Do not confuse business opportunities with confirmed
business growth or actual sales performance.

==================================================
TASK D: STRUCTURED JSON OUTPUT
==================================================

Generate a structured response containing all five states.

For each state include:

- State name.
- Business regions.
- Cultural insights.
- Harvesting insights.
- Business trends.
- Data sources.
- Cultural sentiment.
- Business sentiment.
- Harvesting sentiment.
- Confidence score.
- Supporting evidence.

Also include:

- Festival name.
- Overall summary.
- Research methodology.
- Data limitations.

The response must follow the provided Pydantic
response schema.

==================================================
SENTIMENT CLASSIFICATION RULES
==================================================

Use only these sentiment labels:

Positive
Negative
Neutral

Apply these rules:

1. Positive:
   Evidence indicates favorable cultural participation,
   business activity or harvesting conditions.

2. Negative:
   Evidence indicates unfavorable conditions,
   reduced activity or significant challenges.

3. Neutral:
   Evidence is mixed, insufficient or shows no clear
   positive or negative direction.

4. Do not classify sentiment based only on assumptions.

5. Provide evidence supporting each sentiment.

6. Provide a confidence score between 0 and 1.
   This score represents the model's estimated confidence,
   not statistically measured accuracy.

==================================================
RESEARCH AND RELIABILITY RULES
==================================================

1. Cover all five states without omission.

2. Do not invent statistics, market prices,
   website URLs or research findings.

3. Distinguish verified information from predictions
   and general background knowledge.

4. If current data is unavailable, explicitly mention
   that the information is unavailable.

5. Do not treat Google search interest as actual
   consumer sentiment or business performance.

6. Do not treat commodity prices alone as proof
   of positive or negative harvesting sentiment.

7. Consider regional differences in festival traditions
   and agricultural conditions.

8. Use evidence relevant to the 2027 festival.
   Where 2027-specific information is unavailable,
   clearly identify historical or seasonal context.

9. Do not claim to have visited websites or retrieved
   live information unless that actually occurred.

10. Avoid unsupported conclusions and exaggerated claims.

==================================================
FINAL OUTPUT REQUIREMENTS
==================================================

- Complete all four tasks (A, B, C and D).
- Provide information separately for all five states.
- Use concise, clear and professional language.
- Ensure the response follows the Pydantic schema.
- Provide a useful overall conclusion.
- Include research methodology and limitations.

Provide concise findings and methodology rather than
private internal reasoning.
"""
