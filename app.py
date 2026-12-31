print("===== AI CAREER RECOMMENDATION SYSTEM =====")

# Student details
name = input("Enter your name: ")
age = input("Enter your age: ")
education = input("Enter your education: ")

skills_input = input("Enter your skills separated by commas: ")

skills = [skill.strip().lower() for skill in skills_input.split(",") if skill.strip()]

# Career required skills
careers = {
    "Machine Learning Engineer": ["python", "machine learning", "math"],
    "Web Developer": ["html", "css", "javascript"],
    "Python Developer": ["python", "sql", "django"],
    "Java Developer": ["java", "sql", "oops"]
}

# Student profile
print("\n===== STUDENT PROFILE =====")
print("Name:", name)
print("Age:", age)
print("Education:", education)
print("Skills:", skills)

# Calculate career matching scores
print("\n===== CAREER MATCHING RESULTS =====")

results = []

for career, required_skills in careers.items():
    matched = [skill for skill in required_skills if skill in skills]

    score = (len(matched) / len(required_skills)) * 100

    results.append((career, score, matched))

# Sort careers by highest matching score
results.sort(key=lambda x: x[1], reverse=True)

for career, score, matched in results:
    print(f"\nCareer: {career}")
    print(f"Matching Score: {score:.0f}%")
    print("Matched Skills:", matched)

# STEP 6: SKILL GAP ANALYSIS

print("\n===== SKILL GAP ANALYSIS =====")
print("\nAvailable Careers:")
for career in careers:
    print(career)

target_career = input(
    "Enter your target career: "
).strip().lower()

career_found = False

for career, required_skills in careers.items():

    if career.lower() == target_career:

        career_found = True

        available_skills = [
            skill for skill in required_skills
            if skill in skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in skills
        ]

        print("\nTarget Career:", career)

        print("\nYour Available Skills:")
        print(available_skills)

        print("\nSkills You Need to Learn:")
        print(missing_skills)

        if missing_skills:
            print("\nRecommended Action:")
            print("Start learning:", ", ".join(missing_skills))
        else:
            print("\nCongratulations! You have all the listed skills.")

        break

if not career_found:
    print("Career not found. Please enter a valid career name.")

