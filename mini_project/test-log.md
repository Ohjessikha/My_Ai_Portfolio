
# AI-37: Survey Response Theme Analyzer
# Testing and Validation Log

## 1. Functional Testing

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Upload valid CSV | Dataset loads successfully | | |
| T02 | Upload invalid CSV | Validation error displayed | | |
| T03 | Preview survey data | First 10 rows displayed | | |
| T04 | Calculate satisfaction | Correct average calculated | | |
| T05 | Discover themes | 5–8 themes generated | | |
| T06 | Classify responses | Every response receives one theme | | |
| T07 | View theme frequency | Correct counts displayed | | |
| T08 | Filter by respondent group | Matching rows displayed | | |
| T09 | Download classified CSV | CSV downloads successfully | | |
| T10 | Download theme report | Report downloads successfully | | |

## 2. Edge Case Testing

| Test Case | Input | Expected Behaviour |
|---|---|---|
| One-word answer | Good | Assign one approved theme or Other |
| Multiple-theme answer | An answer discussing two different topics | Assign only the strongest matching theme |
| Empty answer | Blank response | Validation error |
| Invalid satisfaction | 7 | Validation error |
| Duplicate response ID | Repeated ID | Validation error |

## 3. Manual Classification Review

Manually inspect 20 classified responses.

| Response ID | AI Assigned Theme | Human Review | Correct? |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
| 13 | | | |
| 14 | | | |
| 15 | | | |
| 16 | | | |
| 17 | | | |
| 18 | | | |
| 19 | | | |
| 20 | | | |

## 4. Prompt Improvement

Original prompt:
[Paste the original classification prompt]

Identified limitation:
[Describe an issue observed during testing]

Improved prompt:
[Paste the revised classification prompt]

Retest result:
[Describe the actual result]

## 5. Responsible AI Checks

- [ ] Only necessary columns are sent to Groq.
- [ ] No confidential personal data is uploaded.
- [ ] AI-generated themes are reviewed.
- [ ] 20 classifications are manually checked.
- [ ] Counts and averages are calculated using Pandas.
