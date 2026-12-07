https://myaiportfolio-nmecxhndyexskqrvfkaibb.streamlit.app/
# AI-37: Survey Response Theme Analyzer

## 1. Project Overview

The Survey Response Theme Analyzer is a Generative AI-powered application that analyzes survey responses and identifies common themes.

It uses Groq AI to discover recurring topics and classify individual responses into meaningful categories.

The application also provides satisfaction analysis, visualizations, filtering and downloadable reports.

## 2. Objectives

- Analyze survey responses automatically.
- Discover 5–8 common themes using Generative AI.
- Assign each response to exactly one theme or Other.
- Analyze satisfaction levels using Pandas.
- Compare themes across Student, Staff and Parent groups.
- Generate downloadable reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| Pandas | Data processing and analysis |
| Groq API | Generative AI |
| OpenAI GPT-OSS-20B | AI model used through Groq |
| Matplotlib / Streamlit Charts | Data visualization |

## 4. Dataset

The application accepts a CSV file containing:

- response_id
- respondent_group
- question
- answer
- satisfaction

The dataset must contain at least 150 responses.

Respondent groups:
- Student
- Staff
- Parent

A synthetic sample dataset is provided for demonstration.

## 5. Project Workflow

1. Upload or load the survey CSV file.
2. Validate the dataset.
3. Preview survey responses.
4. Calculate average satisfaction using Pandas.
5. Send a sample of responses to Groq AI.
6. Discover 5–8 survey themes.
7. Classify responses in batches.
8. Generate theme frequency charts.
9. Compare themes across respondent groups.
10. Generate and download reports.

## 6. AI Prompting Strategy

Groq AI is used for:

- Theme discovery.
- Response classification.
- Assigning one approved theme to each response.

The classification prompt instructs the model to:
- Use only approved themes.
- Assign exactly one theme per response.
- Use Other when no theme fits.
- Consider question context for short answers.
- Avoid guessing unclear responses.

## 7. Installation and Execution

### Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SurveyResponseThemeAnalyzer
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure Groq API key

Create:

`.streamlit/secrets.toml`

Add:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

Never upload your actual API key to GitHub.

### Run the application

```bash
python -m streamlit run app.py
```

## 8. Testing

Testing includes:

- CSV upload and validation.
- Satisfaction calculations.
- AI theme discovery.
- Response classification.
- Short and ambiguous answers.
- Theme frequency analysis.
- Filtering and report downloads.
- Manual review of 20 classifications.

Refer to `test-log.md` for actual test results.

## 9. Responsible AI

- Only necessary survey fields are sent to the AI model.
- Pandas performs numerical calculations.
- AI-generated classifications should be reviewed manually.
- Short and ambiguous answers may require human judgment.
- Confidential personal information should not be uploaded.

## 10. Project Structure

```text
SurveyResponseThemeAnalyzer/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
├── .gitignore
│
├── data/
│   └── survey_responses.csv
│
└── .streamlit/
    └── secrets.toml
```

## 11. Future Enhancements

- More advanced sentiment analysis.
- Improved theme classification accuracy.
- Interactive analytics dashboard.
- Support for additional survey formats.

## 12. Project Status

Local Streamlit application developed and tested.

Deployment status: To be updated after cloud deployment.
