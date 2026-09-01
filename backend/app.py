"""CampusAI HTTP wrapper.  The domain modules remain the source of truth."""
from __future__ import annotations

import io
import os
import sys
from functools import wraps

from flask import Flask, jsonify, request, send_file, session
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

import auth
import database
from aptitude_test import QUESTIONS as APTITUDE_QUESTIONS, get_random_questions as aptitude_questions
from career_chatbot import get_response
from company_eligibility import COMPANIES, check_eligibility
from mock_interview import QUESTIONS as INTERVIEW_QUESTIONS, evaluate_answer, get_random_questions as interview_questions
from predict import calculate_career_score, predict_placement
from recommendation_engine import generate_recommendations, recommend_career
from report_generator import generate_student_report
from resume_analyzer import analyze_resume, extract_text

app = Flask(__name__, static_folder=os.path.join(ROOT, "frontend"), static_url_path="")
app.config.update(SECRET_KEY=os.environ.get("CAMPUSAI_SECRET", "campusai-local-session-key"), MAX_CONTENT_LENGTH=10 * 1024 * 1024)
database.init_db()

def rows(columns, records):
    return [dict(zip(columns, r)) for r in records]

def current_user():
    return auth.get_user(session["user_id"]) if "user_id" in session else None

def protected(*roles):
    def outer(fn):
        @wraps(fn)
        def wrapped(*args, **kwargs):
            user = current_user()
            if not user:
                return jsonify(error="Please login first."), 401
            if roles and user["role"] not in roles:
                return jsonify(error="Access Denied"), 403
            return fn(user, *args, **kwargs)
        return wrapped
    return outer

@app.get("/")
def index():
    return app.send_static_file("index.html")

@app.post("/api/auth/register")
def register():
    data = request.get_json() or {}
    if not all(data.get(x) for x in ("name", "email", "password", "role")) or data["role"] not in ("student", "faculty", "admin"):
        return jsonify(error="Please complete all registration fields."), 400
    if not auth.register_user(data["name"].strip(), data["email"].strip(), data["password"], data["role"]):
        return jsonify(error="An account with this email already exists."), 409
    return jsonify(message="Registration successful. Please sign in."), 201

@app.post("/api/auth/login")
def login():
    data = request.get_json() or {}
    user = auth.login_user(data.get("email", ""), data.get("password", ""))
    if not user:
        return jsonify(error="Invalid email or password."), 401
    session.clear(); session["user_id"] = user["id"]
    return jsonify(user=user)

@app.post("/api/auth/logout")
def logout():
    session.clear(); return jsonify(message="Signed out.")

@app.get("/api/auth/me")
def me():
    user = current_user()
    return jsonify(user=user) if user else (jsonify(error="Not signed in"), 401)

@app.post("/api/predict-placement")
@protected("student")
def placement(user):
    d = request.get_json() or {}
    required = ("cgpa", "attendance", "backlogs", "programming_skill", "aptitude_score", "communication_skill", "problem_solving_skill", "projects", "internship", "certifications", "hackathons")
    if any(k not in d for k in required): return jsonify(error="Missing placement fields."), 400
    status, probability = predict_placement(d)
    score = calculate_career_score(d)
    database.update_student_profile(user["id"], d["cgpa"], d["attendance"], d["backlogs"], d["programming_skill"], d["communication_skill"], d["aptitude_score"], d["problem_solving_skill"], d["projects"], d["internship"], d["certifications"], d["hackathons"])
    database.save_prediction(user["id"], probability, status, score, "Software Developer")
    return jsonify(status=status, probability=probability, career_score=score, recommended_role="Software Developer")

@app.post("/api/skill-gap")
@protected("student")
def skill_gap(user): return jsonify(recommendations=generate_recommendations(request.get_json() or {}))

@app.post("/api/career-recommendation")
@protected("student")
def career(user): return jsonify(careers=recommend_career(request.get_json() or {}))

@app.get("/api/student/dashboard")
@protected("student")
def student_dashboard(user):
    history = rows(("placement_probability", "career_score", "created_at"), database.get_predictions(user["id"]))
    return jsonify(latest=database.get_latest_prediction(user["id"]), history=history)

@app.get("/api/student/profile")
@protected("student")
def profile(user): return jsonify(profile=database.get_student_profile(user["id"]))

@app.get("/api/report")
@protected("student")
def report(user):
    path = generate_student_report(user, database.get_latest_prediction(user["id"]))
    return send_file(path, mimetype="application/pdf", as_attachment=True, download_name="CampusAI_Report.pdf")

@app.get("/api/certificate")
@protected("student")
def certificate(user):
    achievement = request.args.get("type", "AI Mock Interview Completion")
    if achievement == "AI Mock Interview Completion":
        result = database.get_latest_mock_interview(user["id"])
        if not result: return jsonify(error="Complete an AI mock interview first."), 400
        score, track, date = result[1], result[0], result[5]
    elif achievement == "Online Aptitude Test Completion":
        result = database.get_latest_aptitude_result(user["id"])
        if not result: return jsonify(error="Complete an aptitude test first."), 400
        score, track, date = result[2], "", result[6]
    else: return jsonify(error="Invalid certificate type."), 400
    buffer = io.BytesIO(); pdf = canvas.Canvas(buffer, pagesize=landscape(A4)); width, height = landscape(A4)
    pdf.setLineWidth(5); pdf.rect(35, 35, width-70, height-70); pdf.setLineWidth(1); pdf.rect(48, 48, width-96, height-96)
    pdf.setFont("Helvetica-Bold", 28); pdf.drawCentredString(width/2, height-115, "CAMPUSAI")
    pdf.setFont("Helvetica-Bold", 23); pdf.drawCentredString(width/2, height-160, "CERTIFICATE OF ACHIEVEMENT")
    pdf.setFont("Helvetica", 15); pdf.drawCentredString(width/2, height-205, "This certificate is proudly presented to")
    pdf.setFont("Helvetica-Bold", 28); pdf.drawCentredString(width/2, height-245, user["name"])
    pdf.setFont("Helvetica", 14); pdf.drawCentredString(width/2, height-280, "for successfully completing")
    pdf.setFont("Helvetica-Bold", 18); pdf.drawCentredString(width/2, height-310, achievement)
    if track: pdf.setFont("Helvetica", 13); pdf.drawCentredString(width/2, height-337, f"Track: {track}")
    pdf.setFont("Helvetica-Bold", 16); pdf.drawCentredString(width/2, 95, f"Achievement Score: {score:.1f}%")
    pdf.setFont("Helvetica", 10); pdf.drawCentredString(width/2, 70, f"Completion Date: {date}"); pdf.save(); buffer.seek(0)
    database.save_certificate(user["id"], achievement, score, track)
    return send_file(buffer, mimetype="application/pdf", as_attachment=True, download_name="CampusAI_Certificate.pdf")

@app.post("/api/mock-interview/start")
@protected("student")
def mock_start(user):
    d = request.get_json() or {}; track = d.get("track", "Python")
    if track not in INTERVIEW_QUESTIONS: return jsonify(error="Invalid interview track."), 400
    questions = interview_questions(track, max(3, min(5, int(d.get("count", 5)))))
    session["interview"] = {"track": track, "questions": questions}
    return jsonify(track=track, questions=[{"question": x["question"]} for x in questions])

@app.post("/api/mock-interview/answer")
@protected("student")
def mock_answer(user):
    interview = session.get("interview")
    answers = (request.get_json() or {}).get("answers", [])
    if not interview or len(answers) != len(interview["questions"]): return jsonify(error="Start an interview and answer every question."), 400
    scores = [evaluate_answer(answer or "", q["keywords"]) for answer, q in zip(answers, interview["questions"])]
    score = sum(scores) / len(scores); strengths = [q["question"] for q, s in zip(interview["questions"], scores) if s >= 60]
    weaknesses = [q["question"] for q, s in zip(interview["questions"], scores) if s < 60]
    feedback = "Excellent performance. Keep practicing." if score >= 70 else "Review the key concepts and give more detailed answers."
    database.save_mock_interview(user["id"], interview["track"], score, ", ".join(strengths) or "Keep practicing", ", ".join(weaknesses) or "None", feedback)
    session.pop("interview", None)
    return jsonify(score=score, strengths=strengths, weaknesses=weaknesses, feedback=feedback)

@app.post("/api/resume/analyze")
@protected("student")
def resume(user):
    file = request.files.get("resume")
    if not file or not file.filename.lower().endswith(".pdf"): return jsonify(error="Please upload a PDF resume."), 400
    return jsonify(analyze_resume(extract_text(file)))

@app.get("/api/chatbot")
@protected("student")
def chat_history(user): return jsonify(history=rows(("question", "answer", "date"), database.get_chat_history(user["id"])))

@app.post("/api/chatbot")
@protected("student")
def chatbot(user):
    question = (request.get_json() or {}).get("question", "").strip()
    if not question: return jsonify(error="Ask a question first."), 400
    answer = get_response(question); database.save_chat(user["id"], question, answer)
    return jsonify(question=question, answer=answer)

@app.get("/api/chat-history")
@protected("faculty", "admin")
def all_chat(user): return jsonify(history=rows(("student", "question", "answer", "date"), database.get_all_chat_history()))

@app.get("/api/roadmap")
@protected("student")
def roadmap(user):
    p = database.get_student_profile(user["id"])
    if not p: return jsonify(profile=None, weak_areas=[])
    checks = {"Programming": p["programming_skill"] < 6, "Communication": p["communication_skill"] < 6, "Aptitude": p["aptitude"] < 6, "Problem Solving": p["problem_solving"] < 6, "Projects": p["projects"] < 2, "Internship": p["internship"] == "No", "Certifications": p["certifications"] == 0, "Backlogs": p["backlogs"] > 0}
    return jsonify(profile=p, weak_areas=[k for k,v in checks.items() if v])

@app.get("/api/leaderboard")
@protected("student", "faculty", "admin")
def leaderboard(user): return jsonify(leaderboard=database.get_student_leaderboard())

@app.get("/api/aptitude-test")
@protected("student")
def aptitude_get(user):
    category = request.args.get("category", "Quantitative Aptitude")
    if category not in APTITUDE_QUESTIONS: return jsonify(error="Invalid aptitude category."), 400
    qs = aptitude_questions(category, 5); session["aptitude"] = qs
    return jsonify(category=category, categories=list(APTITUDE_QUESTIONS), questions=[{"question": q["question"], "options":q["options"]} for q in qs])

@app.post("/api/aptitude-test")
@protected("student")
def aptitude_submit(user):
    qs = session.get("aptitude", []); answers = (request.get_json() or {}).get("answers", [])
    if not qs or len(answers) != len(qs): return jsonify(error="Start a test and answer every question."), 400
    correct = sum(a == q["answer"] for a, q in zip(answers, qs)); total = len(qs); pct = correct / total * 100
    performance = "Excellent Performance" if pct >= 80 else "Good Performance" if pct >= 60 else "Average Performance. Keep Practicing." if pct >= 40 else "Needs Improvement. Practice More."
    database.save_aptitude_result(user["id"], correct, total, pct, correct, total-correct, performance); session.pop("aptitude", None)
    return jsonify(score=correct, total_questions=total, percentage=pct, correct_answers=correct, wrong_answers=total-correct, performance=performance)

@app.get("/api/aptitude-history")
@protected("student")
def aptitude_history(user): return jsonify(history=rows(("id","score","total_questions","percentage","correct_answers","wrong_answers","performance","date"), database.get_aptitude_history(user["id"])))

@app.post("/api/company-eligibility")
@protected("student")
def eligibility(user):
    profile = database.get_student_profile(user["id"]); company = (request.get_json() or {}).get("company")
    if not profile: return jsonify(error="Student profile not found."), 404
    if company not in COMPANIES: return jsonify(error="Invalid company."), 400
    eligible, conditions = check_eligibility(profile, company)
    return jsonify(profile=profile, company=company, eligible=eligible, conditions=conditions, companies=list(COMPANIES))

@app.get("/api/faculty/dashboard")
@protected("faculty")
def faculty_dashboard(user):
    stats = database.get_prediction_statistics(); return jsonify(students=rows(("id","name","email","role"), database.get_all_students()), stats={"predictions":stats[0] or 0,"career_score":stats[1] or 0,"placement_probability":stats[2] or 0}, interviews=rows(("student","student_id","track","score","feedback","date"), database.get_all_mock_interviews()))

@app.get("/api/admin/dashboard")
@protected("admin")
def admin_dashboard(user): return jsonify(counts=database.get_dashboard_counts(), users=rows(("id","name","email","role"), auth.get_all_users()))

@app.route("/api/admin/users", methods=["GET","POST"])
@protected("admin")
def admin_users(user):
    if request.method == "GET": return jsonify(users=rows(("id","name","email","role"), auth.get_all_users()))
    d=request.get_json() or {}; ok=auth.register_user(d.get("name",""),d.get("email",""),d.get("password",""),d.get("role","student")); return (jsonify(message="User created"),201) if ok else (jsonify(error="Could not create user."),400)

@app.route("/api/admin/users/<int:user_id>", methods=["PUT","DELETE"])
@protected("admin")
def admin_user(user, user_id):
    if request.method == "DELETE": auth.delete_user(user_id); return jsonify(message="User deleted")
    d=request.get_json() or {}; auth.update_user(user_id,d.get("name"),d.get("email"),d.get("role")); return jsonify(message="User updated")

@app.get("/api/analytics")
@protected("faculty", "admin")
def analytics(user): return jsonify(counts=database.get_dashboard_counts(), predictions=rows(("student_id","placement_probability","career_score","recommended_role","date"),database.get_prediction_data()))

@app.get("/api/placement-report")
@protected("faculty", "admin")
def placement_report(user): return jsonify(records=rows(("name","email","student_id","career_score","placement_probability","status","recommended_role","date"),database.get_all_predictions()))

@app.get("/api/mock-analytics")
@protected("faculty", "admin")
def mock_analytics(user): return jsonify(records=rows(("student","student_id","track","score","feedback","date"),database.get_all_mock_interviews()))

@app.errorhandler(413)
def too_large(e): return jsonify(error="The resume must be under 10 MB."), 413

if __name__ == "__main__": app.run(debug=True, port=5000)
