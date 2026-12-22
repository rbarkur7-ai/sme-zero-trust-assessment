import streamlit as st
import pandas as pd
import altair as alt
from io import BytesIO
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

st.set_page_config(page_title="SME Zero Trust Adoption Assessment", page_icon="🛡️", layout="wide")

CONTROLS = [
    "Multi-factor authentication (MFA)",
    "Identity and access management (IAM)",
    "Least-privilege access",
    "Endpoint security",
    "Network segmentation",
    "Security monitoring and logging",
    "Secure remote access",
]
CRITERIA = [
    "Potential risk coverage",
    "Relative affordability",
    "Low technical / operational complexity",
    "Low ongoing maintenance burden",
    "SME suitability",
]
BASELINE = {
    CONTROLS[0]: [4, 5, 4, 4, 5],
    CONTROLS[1]: [5, 3, 3, 3, 3],
    CONTROLS[2]: [4, 4, 3, 3, 4],
    CONTROLS[3]: [4, 4, 4, 4, 4],
    CONTROLS[4]: [4, 3, 2, 3, 3],
    CONTROLS[5]: [4, 3, 2, 2, 3],
    CONTROLS[6]: [4, 4, 3, 3, 4],
}
DEMO = {
    CONTROLS[0]: [5, 5, 4, 4, 5],
    CONTROLS[1]: [4, 3, 3, 3, 4],
    CONTROLS[2]: [4, 4, 3, 3, 4],
    CONTROLS[3]: [4, 4, 4, 4, 4],
    CONTROLS[4]: [3, 3, 2, 3, 3],
    CONTROLS[5]: [3, 3, 2, 2, 3],
    CONTROLS[6]: [5, 4, 3, 3, 4],
}
CRITERION_HELP = {
    CRITERIA[0]: "Qualitative view of how the control may address relevant identity, device, access, network or detection risks. Not a measured reduction in incidents.",
    CRITERIA[1]: "Relative cost accessibility for an SME, considering likely licensing, infrastructure and implementation effort. Not a vendor quotation.",
    CRITERIA[2]: "How manageable implementation and day-to-day operation may be for a resource-constrained SME.",
    CRITERIA[3]: "How manageable recurring administration, updates, reviews and support may be.",
    CRITERIA[4]: "Overall fit for an SME's likely resources, scale and operating context.",
}
PHASES = {
    "Phase 1 – Critical identities and baseline visibility": [
        "Inventory critical services, users, devices and external connections.",
        "Enable MFA for administrator, email and remote-access accounts.",
        "Confirm essential backups and recovery arrangements; assign a security owner.",
    ],
    "Phase 2 – Endpoint protection and access discipline": [
        "Apply supported updates and enable endpoint protections.",
        "Separate administrator accounts from everyday accounts.",
        "Review permissions and document onboarding, role changes and offboarding.",
        "Review remote-access and third-party accounts.",
    ],
    "Phase 3 – Identity governance and network boundaries": [
        "Improve identity lifecycle management and periodic access reviews.",
        "Identify critical systems and introduce proportionate segmentation.",
        "Document permitted communication paths and test network changes.",
    ],
    "Phase 4 – Monitoring and continuous assurance": [
        "Collect priority logs and assign alert-review ownership.",
        "Define incident escalation and recurring control reviews.",
        "Consider managed monitoring or automation where risk and budget justify it.",
    ],
}


def set_profile(profile):
    for key, value in profile.items():
        st.session_state[key] = value


def load_demo():
    st.session_state.ratings = {k: v[:] for k, v in DEMO.items()}
    set_profile({
        "organisation": "Example SME (fictional)", "country": "India", "size": "Small",
        "sector": "Professional services", "employees": 45, "remote": "Moderate",
        "cloud": "High", "sensitive": "Moderate", "profile_mode": "Fictional viva demonstration",
    })
    for i, control in enumerate(CONTROLS):
        for j, value in enumerate(DEMO[control]):
            st.session_state[f"rating_{i}_{j}"] = value


def reset_baseline():
    st.session_state.ratings = {k: v[:] for k, v in BASELINE.items()}
    set_profile({
        "organisation": "", "country": "India", "size": "Small", "sector": "Professional services",
        "employees": 25, "remote": "Moderate", "cloud": "Moderate", "sensitive": "Moderate",
        "profile_mode": "Project baseline",
    })
    # Restore the sensitivity slider to the project's baseline scenario.
    st.session_state["risk_weight_pct"] = 40
    for i, control in enumerate(CONTROLS):
        for j, value in enumerate(BASELINE[control]):
            st.session_state[f"rating_{i}_{j}"] = value


if "ratings" not in st.session_state:
    st.session_state.ratings = {k: v[:] for k, v in BASELINE.items()}
if "profile_mode" not in st.session_state:
    st.session_state.profile_mode = "Project baseline"

st.title("SME Zero Trust Adoption Assessment Tool")
st.caption("Prototype v0.4 | Transparent, rule-based decision support for the academic project")
st.warning("This tool is not a machine-learning model, security audit, compliance certification, penetration test or guarantee of protection.")

with st.sidebar:
    st.header("Examiner demonstration")
    st.caption("Use synthetic information only. The demo profile is fictional.")
    st.button("Load fictional demo profile", on_click=load_demo, use_container_width=True)
    st.button("Reset to project baseline", on_click=reset_baseline, use_container_width=True)
    st.write(f"**Current mode:** {st.session_state.profile_mode}")
    st.divider()
    st.header("SME profile")
    st.text_input("Organisation name (optional)", key="organisation")
    st.selectbox("Assessment context", ["India", "Other"], key="country")
    st.selectbox("Enterprise size", ["Micro", "Small", "Medium", "Other / not classified"], key="size")
    st.selectbox("Sector", ["Manufacturing", "Professional services", "Retail / e-commerce", "Healthcare", "Education", "Technology / IT services", "Other"], key="sector")
    st.number_input("Approximate employees", min_value=1, max_value=100000, step=1, key="employees")
    st.selectbox("Remote / third-party access", ["Low", "Moderate", "High"], key="remote")
    st.selectbox("Cloud service dependence", ["Low", "Moderate", "High"], key="cloud")
    st.selectbox("Sensitivity of business information", ["Low", "Moderate", "High"], key="sensitive")
    st.caption("Profile fields provide context only; they do not automatically change the ratings.")

st.markdown("### Demonstration sequence\n1. Load the fictional SME profile.\n2. Review or change a control rating.\n3. Compare equal and risk-prioritised weights.\n4. Review the phased roadmap.\n5. Export the assessment workbook.")

tab1, tab2, tab3, tab4 = st.tabs(["1 · Rating matrix", "2 · Scoring and priorities", "3 · Adoption roadmap", "4 · Method and limitations"])
with tab1:
    st.subheader("Assessment ratings")
    st.info("Project-baseline values reproduce the comparative matrix in the report. Demo values are fictional. Ratings are editable analytical judgements, not measured facts.")
    st.markdown("All criteria use a 1–5 scale. **5 is always more favourable**; for affordability, complexity and maintenance, this means lower relative burden.")
    with st.expander("Understand the five criteria"):
        for criterion, explanation in CRITERION_HELP.items():
            st.markdown(f"**{criterion}:** {explanation}")
    rows = []
    for i, control in enumerate(CONTROLS):
        cols = st.columns([2.6, 1, 1, 1, 1, 1])
        cols[0].markdown(f"**{control}**")
        vals = []
        for j, criterion in enumerate(CRITERIA):
            key = f"rating_{i}_{j}"
            if key not in st.session_state:
                st.session_state[key] = st.session_state.ratings[control][j]
            value = cols[j + 1].selectbox(criterion, [1, 2, 3, 4, 5], key=key, label_visibility="collapsed")
            vals.append(value)
        st.session_state.ratings[control] = vals
        rows.append([control] + vals)
    rating_df = pd.DataFrame(rows, columns=["Control"] + CRITERIA)
    st.dataframe(rating_df, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Weighting and calculated priorities")
    left, right = st.columns(2)
    with left:
        st.markdown("**Base case – equal weights**")
        base_weights = [0.20] * 5
        st.dataframe(pd.DataFrame({"Criterion": CRITERIA, "Weight": ["20%"] * 5}), hide_index=True, use_container_width=True)
    with right:
        st.markdown("**Risk-prioritised sensitivity scenario**")
        risk_weight_pct = st.slider("Risk coverage weight", 20, 60, 40, 5, key="risk_weight_pct")
        risk_weight = risk_weight_pct / 100
        remaining_weight = (1 - risk_weight) / 4
        sensitivity_weights = [risk_weight] + [remaining_weight] * 4
        def display_weight(weight):
            percentage = weight * 100
            return f"{percentage:.0f}%" if abs(percentage - round(percentage)) < 1e-9 else f"{percentage:.1f}%"
        st.dataframe(pd.DataFrame({"Criterion": CRITERIA, "Weight": [display_weight(w) for w in sensitivity_weights]}), hide_index=True, use_container_width=True)
    score_rows = []
    for control, values in st.session_state.ratings.items():
        score_rows.append({
            "Control": control,
            "Equal-weight score": sum(v * w for v, w in zip(values, base_weights)),
            "Sensitivity score": sum(v * w for v, w in zip(values, sensitivity_weights)),
        })
    scores_df = pd.DataFrame(score_rows).sort_values(["Equal-weight score", "Control"], ascending=[False, True]).reset_index(drop=True)
    scores_df.insert(0, "Equal-weight rank", range(1, len(scores_df) + 1))
    st.dataframe(scores_df.style.format({"Equal-weight score": "{:.2f}", "Sensitivity score": "{:.2f}"}), use_container_width=True, hide_index=True)
    chart_data = scores_df[["Control", "Equal-weight score", "Sensitivity score"]].melt(
        id_vars="Control", var_name="Scenario", value_name="Score"
    )
    grouped_chart = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X("Control:N", sort=scores_df["Control"].tolist(), axis=alt.Axis(labelAngle=-35, labelLimit=190, title=None)),
        xOffset="Scenario:N",
        y=alt.Y("Score:Q", scale=alt.Scale(domain=[0, 5]), title="Weighted score (out of 5)"),
        color=alt.Color("Scenario:N", title="Scoring scenario"),
        tooltip=[alt.Tooltip("Control:N"), alt.Tooltip("Scenario:N"), alt.Tooltip("Score:Q", format=".2f")]
    ).properties(height=380)
    st.altair_chart(grouped_chart, use_container_width=True)
    st.caption("The two scenarios are displayed as separate bars, not stacked. Higher scores indicate more favourable adoption conditions under the selected criteria and weights.")
    st.caption("Score = sum of each criterion rating multiplied by its weight. Sensitivity analysis changes weights only; it does not validate the ratings.")
    top = scores_df.iloc[0]
    st.success(f"Highest equal-weight score: {top['Control']} — {top['Equal-weight score']:.2f}/5.")
    st.write("A higher score is a prioritisation signal, not a reason to ignore other controls. Urgent exposures may require immediate action regardless of rank.")

with tab3:
    st.subheader("Suggested phased adoption roadmap")
    st.write("This is a general starting sequence. Tailor it to critical assets, actual exposure, existing capabilities and available resources.")
    for phase, actions in PHASES.items():
        with st.expander(phase, expanded=phase.startswith("Phase 1")):
            for action in actions:
                st.markdown(f"- {action}")
    st.warning("Do not defer a control needed to address an urgent exposure merely because it appears in a later phase.")

with tab4:
    st.subheader("Method and limitations")
    st.markdown("""
- **Research basis:** publicly available standards, government guidance and academic literature, with an Indian SME/MSME emphasis.
- **Controls:** MFA, IAM, least privilege, endpoint security, network segmentation, monitoring/logging and secure remote access.
- **Criteria:** potential risk coverage, relative affordability, low complexity, low maintenance burden and SME suitability.
- **Scale:** 1–5 ordinal ratings; higher is always more favourable.
- **Base calculation:** weighted average using five equal 20% weights.
- **Sensitivity calculation:** risk coverage receives the selected weight; the remaining four criteria share the balance equally.
- **Interpretation:** comparative decision support only. Scores are not empirical effectiveness measures, breach probabilities, vendor quotations or compliance certification.
- **Evidence requirement:** document the source and rationale for each rating before using the assessment for a real organisation.
- **Profile limitation:** profile characteristics provide context but do not currently trigger automatic risk scoring.
""")

st.divider()
st.subheader("Export assessment")
profile_df = pd.DataFrame([{
    "Organisation": st.session_state.organisation or "Not specified",
    "Country/context": st.session_state.country,
    "Enterprise size": st.session_state.size,
    "Sector": st.session_state.sector,
    "Employees": int(st.session_state.employees),
    "Remote / third-party access": st.session_state.remote,
    "Cloud dependence": st.session_state.cloud,
    "Information sensitivity": st.session_state.sensitive,
    "Assessment mode": st.session_state.profile_mode,
}])
ratings_export = pd.DataFrame([{"Control": c, **dict(zip(CRITERIA, v))} for c, v in st.session_state.ratings.items()])
export_scores = pd.DataFrame(score_rows)
workbook = BytesIO()
with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
    profile_df.to_excel(writer, sheet_name="SME Profile", index=False)
    ratings_export.to_excel(writer, sheet_name="Ratings", index=False)
    export_scores.to_excel(writer, sheet_name="Scores", index=False)
    pd.DataFrame({
        "Criterion": CRITERIA,
        "Equal-weight": base_weights,
        "Sensitivity scenario": sensitivity_weights,
    }).to_excel(writer, sheet_name="Scoring Method", index=False)
    wb = writer.book
    header_fill = PatternFill("solid", fgColor="17365D")
    header_font = Font(color="FFFFFF", bold=True)
    bottom_border = Border(bottom=Side(style="thin", color="D9E2F3"))
    for ws in wb.worksheets:
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        ws.row_dimensions[1].height = 32
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                cell.border = bottom_border
        for col in ws.columns:
            letter = get_column_letter(col[0].column)
            longest = max(len(str(cell.value or "")) for cell in col)
            ws.column_dimensions[letter].width = min(max(longest + 3, 14), 42)
    for row in wb["Scores"].iter_rows(min_row=2, min_col=2, max_col=3):
        for cell in row:
            cell.number_format = "0.00"
    for row in wb["Scoring Method"].iter_rows(min_row=2, min_col=2, max_col=3):
        for cell in row:
            cell.number_format = "0%"
    about = wb.create_sheet("About & Formula")
    about.append(["Item", "Description"])
    notes = [
        ("Purpose", "Transparent, rule-based multi-criteria decision-support assessment for SME Zero Trust adoption."),
        ("Scale", "Each criterion is rated from 1 to 5. Higher is more favourable."),
        ("Equal-weight formula", "Sum of (criterion rating × 0.20) across five criteria."),
        ("Sensitivity formula", "Risk coverage uses the selected weight; remaining weight is divided equally across the other four criteria."),
        ("Interpretation", "Scores are analytical judgements, not measured security outcomes or breach probabilities."),
        ("Limitations", "Not a security audit, compliance certification, penetration test, ML prediction or guarantee of protection."),
        ("Evidence", "For real assessments, record public evidence and rationale supporting each rating."),
        ("Profile fields", "Profile characteristics provide context only and do not automatically alter ratings in this prototype."),
    ]
    for note in notes:
        about.append(list(note))
    about.freeze_panes = "A2"
    about.column_dimensions["A"].width = 24
    about.column_dimensions["B"].width = 105
    for cell in about[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for row in about.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = bottom_border
    for r in range(2, about.max_row + 1):
        about.row_dimensions[r].height = 32
st.download_button("Download formatted assessment workbook (Excel)", data=workbook.getvalue(), file_name="sme_zero_trust_assessment_v0.4.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
st.caption("Prototype v0.4. Use synthetic information for demonstrations. Validate ratings against documented evidence before relying on results.")
