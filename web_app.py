import streamlit as st

st.set_page_config(
    page_title="AI Career Recommendation",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Student Career Recommendation")
st.write("Find suitable careers based on your technical skills.")

# Student details
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=15, max_value=60, value=20)
education = st.text_input("Enter your education", placeholder="B.Tech CSE")

# Skills
st.subheader("Your Technical Skills")

skills_list = [
    "Python", "Machine Learning", "HTML", "CSS",
    "JavaScript", "Java", "SQL", "Django",
    "Math", "OOPS"
]

    # Student interests
st.subheader("Your Career Interests")

interests_list = [
    "Artificial Intelligence",
    "Machine Learning",
    "Web Development",
    "Data Science",
    "Software Development"
]

selected_interests = st.multiselect(
    "Select your interests",
    interests_list
)

selected_skills = st.multiselect(
    "Select your skills",
    skills_list
)

# Career requirements
careers = {
    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Math"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript"
    ],
    "Python Developer": [
        "Python", "SQL", "Django"
    ],
    "Java Developer": [
        "Java", "SQL", "OOPS"
    ]
}

# Recommendation button
if st.button("Get Career Recommendations"):

    if not name or not education or not selected_skills:
        st.warning("Please enter your details and select your skills.")

    else:
        st.success(f"Welcome, {name}!")

        # Student profile
        st.header("👨‍🎓 Student Profile")

        col1, col2 = st.columns(2)

        col1.metric("Age", age)
        col2.metric("Total Skills", len(selected_skills))

        st.write("Education:", education)
        st.write("Selected Skills:", ", ".join(selected_skills))

        # Career analysis
        st.header("📊 Career Skill Analysis")

        results = []

        for career, required_skills in careers.items():

            matched = [
                skill for skill in required_skills
                if skill in selected_skills
            ]

            missing = [
                skill for skill in required_skills
                if skill not in selected_skills
            ]

            score = len(matched) / len(required_skills) * 100

            results.append({
                "career": career,
                "score": score,
                "matched": matched,
                "missing": missing
            })

        results.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        # Best career
        best_match = results[0]

        if best_match["score"] > 0:
            st.success(
                f"Best Career Match: {best_match['career']}"
            )
            st.metric(
                "Career Matching Score",
                f"{best_match['score']:.0f}%"
            )
        else:
            st.info(
                "No career match yet. Start learning "
                "the skills listed below!"
            )

        # Show all recommendations
        st.header("🚀 All Career Recommendations")

        for result in results:

            st.subheader(result["career"])

            st.progress(result["score"] / 100)

            st.write(
                f"Matching Score: {result['score']:.0f}%"
            )

            st.write(
                "✅ Available Skills:",
                ", ".join(result["matched"]) or "None"
            )

            st.write(
                "📚 Skills to Learn:",
                ", ".join(result["missing"]) or "None"
            )

            st.divider()

        # Skill analysis summary
        st.header("📖 Your Skill Development Summary")

        st.write(
            f"You currently have {len(selected_skills)} "
            "selected technical skills."
        )

        st.info(
            "Improve your missing skills to increase "
            "your career matching score."
        )