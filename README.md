# SME Zero Trust Adoption Assessment Tool — v0.4

A transparent, rule-based multi-criteria decision-support prototype accompanying the academic project **Cybersecurity Risk Management in SMEs: Cost-Effective Zero-Trust Adoption**.

## Run locally on Windows
1. Extract the ZIP.
2. Open PowerShell in the extracted folder.
3. Create an environment if needed: `py -3.11 -m venv .venv`
4. Install packages: ` .\.venv\Scripts\python.exe -m pip install -r requirements.txt` (omit the leading space).
5. Start the app: ` .\.venv\Scripts\python.exe -m streamlit run app.py` (omit the leading space).
6. Open `http://localhost:8501` if the browser does not open automatically.

PowerShell activation is not required.

## v0.4 changes
- Sensitivity weights now display fractional percentages accurately (for example, 12.5% rather than a rounded 12%).
- The grouped score chart follows the same equal-weight priority order as the results table.
- The scoring formulas and project baseline ratings are unchanged from v0.3.

## Demonstration
Load the fictional SME profile, change a rating, compare the two weighting scenarios, review the adoption roadmap, export the workbook, and use Reset to project baseline to restore report values.

## Scoring and limitations
Five criteria are rated from 1 to 5; higher is more favourable. Base case uses equal 20% weights. Sensitivity case assigns a selected weight to risk coverage and splits the remaining weight equally across the other four criteria. Scores are analytical judgements, not measured security outcomes, breach probabilities, vendor quotations or compliance results. Profile fields provide context only and do not automatically alter ratings. This is not an ML model, security audit, certification, penetration test or guarantee of protection. Use synthetic information for demonstrations.
