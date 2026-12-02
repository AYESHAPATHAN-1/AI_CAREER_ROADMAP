from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# Career database
CAREERS = {
    "AI/ML Engineer": {
        "skills": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "Mathematics",
            "Data Structures"
        ],
        "courses": [
            "Python Programming",
            "Machine Learning",
            "Deep Learning",
            "Artificial Intelligence"
        ],
        "resources": [
            "Python Practice",
            "Machine Learning Projects",
            "AI/ML Certifications"
        ]
    },

    "Data Scientist": {
        "skills": [
            "Python",
            "Statistics",
            "Data Analysis",
            "Machine Learning",
            "SQL"
        ],
        "courses": [
            "Python for Data Science",
            "Statistics",
            "Data Visualization",
            "Machine Learning",
            "SQL"
        ],
        "resources": [
            "Data Analysis Projects",
            "Kaggle Practice",
            "Data Science Courses"
        ]
    },

    "Web Developer": {
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "Python",
            "Problem Solving"
        ],
        "courses": [
            "HTML & CSS",
            "JavaScript",
            "React",
            "Python Flask"
        ],
        "resources": [
            "Web Development Projects",
            "Frontend Practice",
            "Flask Projects"
        ]
    },

    "Cybersecurity Analyst": {
        "skills": [
            "Networking",
            "Linux",
            "Cybersecurity",
            "Python",
            "Problem Solving"
        ],
        "courses": [
            "Computer Networks",
            "Cybersecurity Fundamentals",
            "Ethical Hacking",
            "Linux"
        ],
        "resources": [
            "Cybersecurity Labs",
            "Networking Practice",
            "Security Certifications"
        ]
    },

    "Software Developer": {
        "skills": [
            "Programming",
            "Data Structures",
            "Algorithms",
            "Problem Solving",
            "Git"
        ],
        "courses": [
            "Programming Fundamentals",
            "Data Structures",
            "Algorithms",
            "Object Oriented Programming"
        ],
        "resources": [
            "Coding Practice",
            "DSA Problems",
            "Software Projects"
        ]
    }
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    data = request.get_json()

    skills = data.get("skills", [])
    interests = data.get("interests", [])
    goal = data.get("goal", "")

    # Convert everything to lowercase
    user_data = set()

    for item in skills:
        user_data.add(item.lower())

    for item in interests:
        user_data.add(item.lower())

    recommendations = []

    for career, details in CAREERS.items():

        career_skills = [
            skill.lower()
            for skill in details["skills"]
        ]

        # Calculate matching skills
        matches = 0

        for skill in career_skills:
            if skill in user_data:
                matches += 1

        score = int((matches / len(career_skills)) * 100)

        # Goal-based bonus
        if goal:
            goal_lower = goal.lower()

            if career.lower().split()[0] in goal_lower:
                score += 10

        if score > 100:
            score = 100

        recommendations.append({
            "career": career,
            "score": score,
            "skills": details["skills"],
            "courses": details["courses"],
            "resources": details["resources"]
        })

    # Sort by score
    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return jsonify({
        "success": True,
        "recommendations": recommendations[:3]
    })


if __name__ == "__main__":
    app.run(debug=True)