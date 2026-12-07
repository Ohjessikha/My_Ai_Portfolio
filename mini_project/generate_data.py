
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# Survey questions and sample answers
survey_data = {
    "Teaching Quality": [
        "The teachers explain concepts clearly and use practical examples.",
        "Some lectures are difficult to understand because they move too fast.",
        "The teaching methods are interactive and make learning interesting.",
        "More practical demonstrations and real-world examples are needed.",
        "The faculty are knowledgeable and always clarify our doubts."
    ],

    "Infrastructure": [
        "The classrooms are clean and have comfortable seating.",
        "The computer laboratories need better systems and internet facilities.",
        "The library has useful books and a peaceful study environment.",
        "The campus needs better drinking water and washroom facilities.",
        "The laboratory equipment should be upgraded regularly."
    ],

    "Workload": [
        "There are too many assignments and deadlines to manage.",
        "The workload is reasonable and gives enough time to study.",
        "Multiple examinations and assignments create unnecessary stress.",
        "More time should be provided for completing project work.",
        "The academic schedule is manageable most of the time."
    ],

    "Communication": [
        "Important announcements are shared clearly and on time.",
        "Information about events and examinations is often delayed.",
        "The management should improve communication with students.",
        "Teachers communicate effectively with parents and students.",
        "We need a common platform for all important announcements."
    ],

    "Student Support": [
        "The staff are friendly and help students whenever needed.",
        "More career guidance and placement training would be helpful.",
        "The counselling and mentoring facilities are useful.",
        "Students need more support when facing academic difficulties.",
        "The institution provides good opportunities for skill development."
    ],

    "Scheduling": [
        "The class timetable is convenient and well organised.",
        "Frequent timetable changes make it difficult to plan our day.",
        "Examination dates should be announced well in advance.",
        "There should be more breaks between long lecture sessions.",
        "The event schedule sometimes conflicts with regular classes."
    ]
}

groups = ["Student", "Staff", "Parent"]

questions = {
    "Teaching Quality": "How would you rate the teaching and learning experience?",
    "Infrastructure": "What is your opinion about the institution's facilities?",
    "Workload": "How do you feel about the academic workload?",
    "Communication": "How effective is communication in the institution?",
    "Student Support": "How would you describe the support provided?",
    "Scheduling": "What do you think about the timetable and scheduling?"
}

satisfaction_scores = {
    "Teaching Quality": [5, 2, 4, 3, 5],
    "Infrastructure": [4, 2, 5, 2, 3],
    "Workload": [2, 4, 1, 3, 4],
    "Communication": [5, 2, 2, 4, 3],
    "Student Support": [5, 3, 4, 2, 5],
    "Scheduling": [4, 2, 3, 2, 4]
}

records = []

# Generate 180 survey responses
for i in range(180):

    group = groups[i % 3]

    themes = list(survey_data.keys())
    theme = themes[(i // 3) % len(themes)]

    variation = (i // 18) % 5

    answer = survey_data[theme][variation]
    score = satisfaction_scores[theme][variation]

    # Add a few realistic edge cases
    if i == 0:
        answer = "Good"

    if i == 1:
        answer = "The teachers are helpful, but the timetable changes frequently."

    records.append({
        "response_id": f"RESP{i + 1:03d}",
        "respondent_group": group,
        "question": questions[theme],
        "answer": answer,
        "satisfaction": score
    })

# Create DataFrame
df = pd.DataFrame(records)

# Save CSV file
df.to_csv("data/survey_responses.csv", index=False)

print("SUCCESS! Dataset created.")
print("Total responses:", len(df))
print("\nRespondent groups:")
print(df["respondent_group"].value_counts())
print("\nAverage satisfaction:")
print(df.groupby("respondent_group")["satisfaction"].mean())
print("\nDataset saved to data/survey_responses.csv")
