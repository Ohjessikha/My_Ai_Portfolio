
import os
import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Survey Response Theme Analyzer",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# 2. PROJECT PATHS AND SETTINGS
# =========================================================

PROJECT_DIR = Path(__file__).parent
DATA_PATH = PROJECT_DIR / "data" / "survey_responses.csv"

REQUIRED_COLUMNS = [
    "response_id",
    "respondent_group",
    "question",
    "answer",
    "satisfaction"
]

VALID_GROUPS = ["Student", "Staff", "Parent"]

BATCH_SIZE = 20


# =========================================================
# 3. CUSTOM CSS - READABLE COLOURS
# =========================================================

st.markdown("""
<style>

/* FIX: Make text inside blue, brown and coloured alert boxes visible */

[data-testid="stAlert"],
[data-testid="stAlert"] * {
    color: #ffffff !important;
}

/* Make alert text bright white and readable */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #ffffff !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

/* Alert icons */
[data-testid="stAlert"] svg {
    color: #ffffff !important;
    fill: #ffffff !important;
}

/* Ensure normal dashboard text remains dark */
.stApp p,
.stApp label {
    color: #263449;
}


/* Main application background */
.stApp {
    background-color: #f4f7fc;
    color: #172033;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #173b70 !important;
    font-weight: 750 !important;
}

/* Normal text */
p, label, li, span {
    color: #263449;
}

/* Main content */
[data-testid="stMain"] {
    background-color: #f4f7fc;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #e8eef8;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #172033 !important;
}

/* Buttons */
.stButton > button {
    background-color: #174ea6 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 10px 18px !important;
    font-weight: 650 !important;
}

.stButton > button p,
.stButton > button span {
    color: #ffffff !important;
}

.stButton > button:hover {
    background-color: #103b82 !important;
    color: #ffffff !important;
}

/* Download buttons */
.stDownloadButton > button {
    background-color: #087b68 !important;
    color: #ffffff !important;
    border-radius: 8px !important;
}

.stDownloadButton > button p {
    color: #ffffff !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #ffffff;
    border: 1px solid #d8e2f0;
    padding: 18px;
    border-radius: 12px;
}

/* Metric labels and values */
[data-testid="stMetricLabel"] p {
    color: #40516a !important;
}

[data-testid="stMetricValue"] {
    color: #173b70 !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background-color: #ffffff;
}

/* Information, warning and success boxes */
/* =========================================================
   FIXED ALERT BOXES (st.success, st.info, st.warning, st.error)
   ========================================================= */
[data-testid="stAlert"] {
    border-radius: 10px !important;
}

/* Force all text, markdown paragraphs, and icons inside alerts to be bright white */
[data-testid="stAlert"],
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] strong {
    color: #ffffff !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

[data-testid="stAlert"] svg {
    fill: #ffffff !important;
    color: #ffffff !important;
}


/* Input labels */
.stTextInput label,
.stSelectbox label,
.stFileUploader label,
.stNumberInput label {
    color: #172033 !important;
    font-weight: 600;
}

/* Expander */
[data-testid="stExpander"] {
    background-color: #ffffff;
    border: 1px solid #d8e2f0;
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #d8e2f0;
}

/* Theme cards */
.theme-card {
    background-color: #ffffff;
    border: 1px solid #cbd9ed;
    border-left: 5px solid #2864b4;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
    color: #172033 !important;
}

.theme-card h4 {
    color: #173b70 !important;
}

.theme-card p {
    color: #263449 !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. GROQ CLIENT
# =========================================================

def get_groq_client():

    api_key = None

    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        pass

    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "Groq API key not found. Add GROQ_API_KEY "
            "to .streamlit/secrets.toml."
        )

    return Groq(api_key=api_key)


MODEL_NAME = "openai/gpt-oss-20b"


# =========================================================
# 5. JSON EXTRACTION
# =========================================================

def extract_json(text):

    text = text.strip()

    # Remove Markdown code fences if returned
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    return json.loads(text)


# =========================================================
# 6. HEADER
# =========================================================

st.title("📊 Survey Response Theme Analyzer")

st.markdown("""
Analyze survey responses using Generative AI.

Discover common themes, classify individual responses,
compare respondent groups and generate meaningful reports.
""")

st.divider()


# =========================================================
# 7. SIDEBAR
# =========================================================

st.sidebar.title("⚙️ Project Controls")

st.sidebar.markdown("""
**Survey Analyzer**

Upload your survey CSV file or use the
provided sample dataset.
""")

use_sample = st.sidebar.checkbox(
    "Use sample survey dataset",
    value=True
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "AI Model: Groq - openai/gpt-oss-20b"
)

st.sidebar.caption(
    "Analytics: Python and Pandas"
)


# =========================================================
# 8. LOAD DATASET
# =========================================================

uploaded_file = st.file_uploader(
    "📁 Upload your survey CSV file",
    type=["csv"]
)

df = None

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)
        st.success("Uploaded CSV file successfully.")

    except Exception as e:
        st.error(f"Unable to read CSV file: {e}")

elif use_sample:

    if DATA_PATH.exists():

        try:
            df = pd.read_csv(DATA_PATH)
            st.success("Sample dataset loaded successfully.")

        except Exception as e:
            st.error(f"Unable to load sample dataset: {e}")

    else:
        st.warning(
            "Sample dataset not found. "
            "Run generate_data.py first or upload a CSV file."
        )

else:
    st.info("Upload a CSV file to begin.")


# =========================================================
# 9. VALIDATE DATASET
# =========================================================

if df is not None:

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:

        st.error(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

        st.stop()

    df = df[REQUIRED_COLUMNS].copy()

    df["satisfaction"] = pd.to_numeric(
        df["satisfaction"],
        errors="coerce"
    )

    validation_errors = []

    if df.empty:
        validation_errors.append("The dataset is empty.")

    if df["response_id"].isna().any():
        validation_errors.append("Some response IDs are missing.")

    if df["response_id"].duplicated().any():
        validation_errors.append("Duplicate response IDs found.")

    if df["respondent_group"].isna().any():
        validation_errors.append("Respondent groups are missing.")

    if not df["respondent_group"].isin(VALID_GROUPS).all():
        validation_errors.append(
            "Respondent groups must be Student, Staff or Parent."
        )

    if df["question"].isna().any():
        validation_errors.append("Some questions are missing.")

    if df["answer"].isna().any():
        validation_errors.append("Some answers are missing.")

    if df["answer"].astype(str).str.strip().eq("").any():
        validation_errors.append("Some answers are empty.")

    if df["satisfaction"].isna().any():
        validation_errors.append(
            "Satisfaction values must be numeric."
        )

    elif not df["satisfaction"].between(1, 5).all():
        validation_errors.append(
            "Satisfaction values must be between 1 and 5."
        )

    if len(df) < 150:
        validation_errors.append(
            "The assignment requires at least 150 responses."
        )

    if validation_errors:

        st.error("Please correct the following data problems:")

        for error in validation_errors:
            st.write("❌", error)

        st.stop()

    st.success("Dataset validation completed successfully.")

    # =====================================================
    # 10. OVERVIEW DASHBOARD
    # =====================================================

    st.header("📈 Survey Overview")

    total_responses = len(df)

    total_groups = df["respondent_group"].nunique()

    average_satisfaction = df["satisfaction"].mean()

    student_count = (
        df["respondent_group"] == "Student"
    ).sum()

    staff_count = (
        df["respondent_group"] == "Staff"
    ).sum()

    parent_count = (
        df["respondent_group"] == "Parent"
    ).sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Responses", total_responses)

    col2.metric("Respondent Groups", total_groups)

    col3.metric(
        "Average Satisfaction",
        f"{average_satisfaction:.2f} / 5"
    )

    col4.metric(
        "Total Questions",
        df["question"].nunique()
    )

    st.markdown("### Respondent Group Distribution")

    group_counts = (
        df["respondent_group"]
        .value_counts()
        .reindex(VALID_GROUPS, fill_value=0)
    )

    st.bar_chart(group_counts)

    st.markdown("### Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    st.caption(f"Dataset contains {len(df)} valid responses.")

    # =====================================================
    # 11. SATISFACTION ANALYSIS
    # =====================================================

    st.divider()

    st.header("⭐ Satisfaction Analysis")

    satisfaction_by_group = (
        df.groupby("respondent_group")["satisfaction"]
        .mean()
        .reindex(VALID_GROUPS)
        .dropna()
    )

    st.bar_chart(satisfaction_by_group)

    satisfaction_table = (
        df.groupby("respondent_group")
        .agg(
            Response_Count=("response_id", "count"),
            Average_Satisfaction=("satisfaction", "mean")
        )
        .reset_index()
    )

    satisfaction_table["Average_Satisfaction"] = (
        satisfaction_table["Average_Satisfaction"].round(2)
    )

    st.dataframe(
        satisfaction_table,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # 12. AI THEME DISCOVERY
    # =====================================================

    st.divider()

    st.header("🤖 AI Theme Discovery")

    st.write(
        "Groq AI examines a sample of survey answers "
        "and identifies common topics."
    )

    if st.button(
        "✨ Discover Survey Themes",
        key="discover_themes"
    ):

        try:

            client = get_groq_client()

            sample = df[["question", "answer"]].head(80)

            sample_text = sample.to_json(
                orient="records",
                force_ascii=False
            )

            prompt = f"""
You are an expert survey analyst.

Analyze these survey responses and identify
5 to 8 meaningful recurring themes.

Return ONLY valid JSON in this format:

{{
  "themes": [
    {{
      "name": "Theme name",
      "description": "Short description"
    }}
  ]
}}

Rules:
- Identify 5 to 8 themes.
- Use short, meaningful theme names.
- Avoid duplicate themes.
- Themes must represent actual response content.
- Do not invent information.

Survey responses:
{sample_text}
"""

            with st.spinner("AI is discovering themes..."):

                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.2
                )

                result = extract_json(
                    response.choices[0].message.content
                )

            themes = result.get("themes", [])

            if not isinstance(themes, list):
                raise ValueError("Invalid themes format.")

            if not 5 <= len(themes) <= 8:
                raise ValueError(
                    "AI must return between 5 and 8 themes. "
                    "Please try again."
                )

            valid_themes = []

            for theme in themes:

                if (
                    isinstance(theme, dict)
                    and theme.get("name")
                    and theme.get("description")
                ):
                    valid_themes.append({
                        "name": str(theme["name"]).strip(),
                        "description": str(
                            theme["description"]
                        ).strip()
                    })

            if len(valid_themes) != len(themes):
                raise ValueError("Some returned themes were invalid.")

            theme_names = [
                theme["name"] for theme in valid_themes
            ]

            if len(set(theme_names)) != len(theme_names):
                raise ValueError("AI returned duplicate theme names.")

            st.session_state["discovered_themes"] = valid_themes
            st.session_state.pop("classified_data", None)

            st.success("Themes discovered successfully!")

        except Exception as e:
            st.error(f"Theme discovery failed: {e}")

    # Display discovered themes

    if "discovered_themes" in st.session_state:

        themes = st.session_state["discovered_themes"]

        st.subheader("Discovered Themes")

        for index, theme in enumerate(themes, start=1):

            with st.container(border=True):

                st.markdown(
                    f"**{index}. {theme['name']}**"
                )

                st.write(theme["description"])

    else:

        st.info(
            "Click Discover Survey Themes to generate "
            "themes using Groq AI."
        )

    # =====================================================
    # 13. AI RESPONSE CLASSIFICATION
    # =====================================================

    st.divider()

    st.header("🏷️ AI Response Classification")

    st.write(
        "Each survey answer will be assigned exactly one "
        "discovered theme or Other."
    )

    if "discovered_themes" in st.session_state:

        themes = st.session_state["discovered_themes"]

        theme_names = [
            theme["name"] for theme in themes
        ]

        approved_themes = theme_names + ["Other"]

        if st.button(
            "🚀 Classify All Survey Responses",
            key="classify_responses"
        ):

            try:

                client = get_groq_client()

                all_assignments = []

                progress = st.progress(0)

                status = st.empty()

                total_batches = (
                    len(df) + BATCH_SIZE - 1
                ) // BATCH_SIZE

                for batch_number, start in enumerate(
                    range(0, len(df), BATCH_SIZE),
                    start=1
                ):

                    batch = df.iloc[
                        start:start + BATCH_SIZE
                    ]

                    batch_data = batch[
                        ["response_id", "question", "answer"]
                    ].to_json(
                        orient="records",
                        force_ascii=False
                    )

                    prompt = f"""
You are a careful survey response classifier.

Assign exactly ONE theme to every response.

APPROVED THEMES:
{json.dumps(approved_themes, ensure_ascii=False)}

RESPONSES:
{batch_data}

Return ONLY valid JSON in this format:

{{
  "assignments": [
    {{
      "response_id": "RESP001",
      "theme": "Approved theme"
    }}
  ]
}}


IMPORTANT RULES:
1. Every response ID must appear exactly once.
2. Do not create new themes.
3. Use only the approved themes.
4. Use Other if no theme fits the response.
5. If a response fits multiple themes, choose the
   strongest and most relevant theme.
6. Preserve the original response IDs.
7. Do not omit short or one-word answers.
8. For very short answers such as "Good", "Okay",
   or "Bad", use the question context and available
   meaning before assigning a theme.
9. Do not guess the meaning of unclear answers.
   Use Other when there is insufficient information.
10. Return only valid JSON in the requested format.

"""

                    status.write(
                        f"Processing batch {batch_number} "
                        f"of {total_batches}..."
                    )

                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        response_format={"type": "json_object"},
                        temperature=0
                    )

                    result = extract_json(
                        response.choices[0].message.content
                    )

                    assignments = result.get("assignments")

                    if not isinstance(assignments, list):
                        raise ValueError(
                            f"Invalid assignments in batch {batch_number}."
                        )

                    expected_ids = set(
                        batch["response_id"].astype(str)
                    )

                    received_ids = []

                    for item in assignments:

                        if not isinstance(item, dict):
                            raise ValueError(
                                "Invalid assignment object."
                            )

                        response_id = str(
                            item.get("response_id", "")
                        )

                        theme = str(
                            item.get("theme", "")
                        ).strip()

                        if theme not in approved_themes:
                            raise ValueError(
                                f"Unknown theme returned: {theme}"
                            )

                        received_ids.append(response_id)

                        all_assignments.append({
                            "response_id": response_id,
                            "theme": theme
                        })

                    if len(received_ids) != len(expected_ids):
                        raise ValueError(
                            f"Incorrect number of assignments "
                            f"in batch {batch_number}."
                        )

                    if len(set(received_ids)) != len(received_ids):
                        raise ValueError(
                            f"Duplicate response IDs in "
                            f"batch {batch_number}."
                        )

                    if set(received_ids) != expected_ids:
                        raise ValueError(
                            f"Missing or unexpected response IDs "
                            f"in batch {batch_number}."
                        )

                    progress.progress(
                        batch_number / total_batches
                    )

                # Verify complete dataset classification

                assignment_df = pd.DataFrame(all_assignments)

                if len(assignment_df) != len(df):
                    raise ValueError(
                        "The total number of assignments does not match "
                        "the dataset."
                    )

                if assignment_df["response_id"].duplicated().any():
                    raise ValueError(
                        "Duplicate response IDs found."
                    )

                if set(assignment_df["response_id"]) != set(
                    df["response_id"].astype(str)
                ):
                    raise ValueError(
                        "Some responses were not classified correctly."
                    )

                # Merge using response ID

                classified_df = df.copy()

                classified_df["response_id"] = (
                    classified_df["response_id"].astype(str)
                )

                classified_df = classified_df.merge(
                    assignment_df,
                    on="response_id",
                    how="left",
                    validate="one_to_one"
                )

                if classified_df["theme"].isna().any():
                    raise ValueError(
                        "Some responses have no theme."
                    )

                st.session_state["classified_data"] = classified_df

                progress.progress(1.0)

                status.success(
                    "All survey responses classified successfully!"
                )

            except Exception as e:

                st.error(
                    f"Classification failed: {e}"
                )

                st.info(
                    "Please try classification again. "
                    "No incomplete classification result was saved."
                )

    else:

        st.warning(
            "Discover themes first. Then you can classify responses."
        )

    # =====================================================
    # 14. CLASSIFICATION RESULTS
    # =====================================================

    if "classified_data" in st.session_state:

        classified_df = st.session_state["classified_data"]

        st.subheader("Classification Results")

        st.metric(
            "Classified Responses",
            len(classified_df)
        )

        st.dataframe(
            classified_df,
            use_container_width=True,
            hide_index=True
        )

        # Theme frequency

        st.markdown("### Theme Frequency")

        theme_counts = (
            classified_df["theme"]
            .value_counts()
            .rename_axis("Theme")
            .reset_index(name="Response Count")
        )

        st.bar_chart(
            theme_counts.set_index("Theme")
        )

        # Theme distribution by respondent group

        st.markdown("### Theme Distribution by Respondent Group")

        group_theme_counts = pd.crosstab(
            classified_df["respondent_group"],
            classified_df["theme"]
        )

        st.bar_chart(group_theme_counts)

        # Filter

        st.markdown("### Filter Classified Responses")

        selected_group = st.selectbox(
            "Select respondent group",
            ["All"] + VALID_GROUPS
        )

        selected_theme = st.selectbox(
            "Select theme",
            ["All"] + approved_themes
        )

        filtered_df = classified_df.copy()

        if selected_group != "All":

            filtered_df = filtered_df[
                filtered_df["respondent_group"] == selected_group
            ]

        if selected_theme != "All":

            filtered_df = filtered_df[
                filtered_df["theme"] == selected_theme
            ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        # =================================================
        # 15. THEME REPORT
        # =================================================

        st.divider()

        st.header("📝 Theme Analysis Report")

        report_lines = []

        report_lines.append(
            "# Survey Response Theme Analysis Report\n"
        )

        report_lines.append(
            f"Total Responses: {len(classified_df)}\n"
        )

        report_lines.append(
            f"Average Satisfaction: "
            f"{classified_df['satisfaction'].mean():.2f}/5\n"
        )

        report_lines.append("## Discovered Themes\n")

        for theme in themes:

            theme_name = theme["name"]

            theme_rows = classified_df[
                classified_df["theme"] == theme_name
            ]

            count = len(theme_rows)

            report_lines.append(
                f"### {theme_name}\n"
            )

            report_lines.append(
                f"Description: {theme['description']}\n"
            )

            report_lines.append(
                f"Number of Responses: {count}\n"
            )

            if count > 0:

                quote = str(
                    theme_rows.iloc[0]["answer"]
                )

                report_lines.append(
                    f"Representative Quote: \"{quote}\"\n"
                )

            else:

                report_lines.append(
                    "Representative Quote: No responses assigned.\n"
                )

            report_lines.append("\n")

        # Other category

        other_rows = classified_df[
            classified_df["theme"] == "Other"
        ]

        report_lines.append("### Other\n")

        report_lines.append(
            f"Number of Responses: {len(other_rows)}\n"
        )

        if len(other_rows) > 0:

            report_lines.append(
                "Representative Quote: "
                f"\"{other_rows.iloc[0]['answer']}\"\n"
            )

        report_text = "\n".join(report_lines)

        st.text_area(
            "Generated Theme Report",
            report_text,
            height=350
        )

        st.download_button(
            label="⬇️ Download Theme Report",
            data=report_text,
            file_name="survey_theme_report.md",
            mime="text/markdown"
        )

        # Download classified CSV

        csv_data = classified_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Classified CSV",
            data=csv_data,
            file_name="classified_survey_responses.csv",
            mime="text/csv"
        )

    # =====================================================
    # 16. RESPONSIBLE AI
    # =====================================================

    st.divider()

    st.header("🔐 Responsible AI")

    st.info("""
    - AI is used to discover themes and classify responses.
    - Pandas calculates all counts, totals and averages.
    - AI-generated classifications should be manually reviewed.
    - Short and ambiguous responses may require human judgment.
    - Only necessary survey fields are sent to the AI model.
    - Do not upload confidential or personally identifiable data.
    """)

    st.caption(
        "This project uses synthetic sample survey data "
        "for demonstration unless a different dataset is uploaded."
    )

    # =====================================================
    # 17. FOOTER
    # =====================================================

    st.divider()

    st.markdown(
        "<p style='text-align:center; color:#52647d;'>"
        "Survey Response Theme Analyzer | "
        "Powered by Python, Pandas, Streamlit and Groq AI"
        "</p>",
        unsafe_allow_html=True
    )
