def generate_recommendations(missing_skills):

    recommendations = []

    learning_resources = {
        "Python": "Practice Python programming and projects.",
        "SQL": "Learn SQL queries, joins and database management.",
        "Flask": "Build web applications using Flask.",
        "Machine Learning": "Learn ML algorithms and practical projects.",
        "Pandas": "Practice data analysis using Pandas.",
        "NumPy": "Learn numerical computing using NumPy.",
        "Java": "Practice Java programming and OOP concepts.",
        "AWS": "Learn cloud computing using AWS."
    }

    for skill in missing_skills:

        suggestion = learning_resources.get(skill)

        if suggestion:
            recommendations.append(suggestion)

    return recommendations