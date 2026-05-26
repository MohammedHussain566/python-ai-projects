import re
import json


def extract_resume_info(text):
    """
    Extracts name, phone number, and top skills from resume text.
    """

    # Extract phone number
    phone_match = re.search(r'\b\d{10}\b', text)
    phone = phone_match.group() if phone_match else "Not Found"

    # Extract email
    email_match = re.search(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        text
    )
    email = email_match.group() if email_match else "Not Found"

    # Extract name (first line)
    lines = text.strip().split('\n')
    name = lines[0].strip()

    # Skill keywords
    skill_keywords = [
        "Python",
        "React",
        "SQL",
        "Machine Learning",
        "Java",
        "C++",
        "JavaScript"
    ]

    found_skills = []

    for skill in skill_keywords:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    # Keep top 3 skills
    top_skills = found_skills[:3]

    result = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Top Skills": top_skills
    }

    return result


def read_resume(filename):
    """
    Reads resume text file.
    """
    with open(filename, 'r') as file:
        return file.read()


def main():
    print("\n===== RESUME INFORMATION EXTRACTOR =====\n")

    try:
        resume_text = read_resume("resume.txt")

        extracted_info = extract_resume_info(resume_text)

        print(json.dumps(extracted_info, indent=4))

    except FileNotFoundError:
        print("Error: resume.txt file not found.")


if __name__ == "__main__":
    main()