from flask import Flask, render_template, request
from utils.resume_parser import extract_resume_text
from utils.skill_analyzer import extract_skills
from utils.job_matcher import match_job_skills
import os
from reportlab.pdfgen import canvas
from flask import send_file, session
from io import BytesIO
from utils.recommendation import generate_recommendations
from utils.job_recommender import recommend_job_roles
from utils.history_manager import save_history
app = Flask(__name__)
app.secret_key = "resume_analyzer_secret_key"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        file = request.files["resume"]
        job_description = request.form["job_description"]

        if not file or file.filename == "":
            return "Please upload a resume."

        if not file.filename.lower().endswith(".pdf"):
            return "Only PDF files are allowed."

        if file.mimetype != "application/pdf":
            return "Invalid file type. Please upload a PDF."
        
        file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(file_path)

        resume_text = extract_resume_text(file_path)
        skills = extract_skills(resume_text)
        job_roles = recommend_job_roles(skills)
        matched, missing, score = match_job_skills(
            skills, job_description
        )
        if score >= 80:
            evaluation = "Excellent"
        elif score >= 60:
            evaluation = "Good"
        elif score >= 40:
            evaluation = "Average"
        else:
            evaluation = "Needs Improvement"

        history = save_history(
                 skills,
              matched,
               missing,
              score
            )
        recommendations = generate_recommendations(missing)
        session["report_data"] = {
    "skills": skills,
    "matched": matched,
    "missing": missing,
    "score": round(score, 2),
    "evaluation": evaluation,
    "recommendations": recommendations
}
       
        os.remove(file_path)

        return render_template(
            "index.html",
            skills=skills,
            matched=matched,
            missing=missing,
            score=round(score, 2),
            recommendations=recommendations,
            evaluation=evaluation,
            job_roles=job_roles
        )

    return render_template("index.html")
@app.route("/download_report")
def download_report():

    data = session.get("report_data")

    if not data:
        return "Please analyze a resume first."

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer)

    pdf.setTitle("Resume Analysis Report")

    pdf.drawString(50, 800, "AI RESUME ANALYSIS REPORT")

    pdf.drawString(50, 750, f"Match Score: {data['score']}%")

    pdf.drawString(50, 710, "Detected Skills:")

    y = 680
    for skill in data["skills"]:
        pdf.drawString(70, y, f"- {skill}")
        y -= 20

    y -= 20
    pdf.drawString(50, y, "Matched Skills:")

    y -= 30
    for skill in data["matched"]:
        pdf.drawString(70, y, f"- {skill}")
        y -= 20

    y -= 20
    pdf.drawString(50, y, "Missing Skills:")

    y -= 30
    for skill in data["missing"]:
        pdf.drawString(70, y, f"- {skill}")
        y -= 20

    y -= 20
    pdf.drawString(50, y, "Overall Evaluation:")
    y -= 25
    pdf.drawString(70, y, data["evaluation"])

    y -= 30
    pdf.drawString(50, y, "Improvement Suggestions:")

    y -= 25
    for recommendation in data["recommendations"]:
        pdf.drawString(70, y, "- " + recommendation)
        y -= 20
    
    pdf.save()

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Resume_Analysis_Report.pdf",
        mimetype="application/pdf"
    )
print(app.url_map)
if __name__ == "__main__":
    app.run(debug=True)