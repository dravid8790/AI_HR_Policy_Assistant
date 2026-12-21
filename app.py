
import os
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from werkzeug.utils import secure_filename
from assistant import HRPolicyAssistant

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key-before-deployment")
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR, "uploads")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")
assistant = HRPolicyAssistant(os.path.join(BASE_DIR, "data", "policies.json"))

def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not session.get("is_admin"):
            return redirect(url_for("admin_login"))
        return func(*args, **kwargs)
    return wrapper

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Please enter a question."}), 400
    if len(message) > 1000:
        return jsonify({"error": "Please keep your question under 1,000 characters."}), 400
    result = assistant.get_response(message)
    assistant.log_interaction(message, result["category"], result["confidence"])
    return jsonify(result)

@app.route("/api/feedback", methods=["POST"])
def feedback():
    payload = request.get_json(silent=True) or {}
    rating = payload.get("rating")
    comment = (payload.get("comment") or "").strip()[:500]
    if rating not in ["helpful", "not_helpful"]:
        return jsonify({"error": "Invalid feedback value."}), 400
    assistant.save_feedback(rating, comment)
    return jsonify({"message": "Thank you for your feedback."})

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["is_admin"] = True
            return redirect(url_for("dashboard"))
        flash("Incorrect password. Please try again.", "error")
    return render_template("login.html")

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/admin")
@admin_required
def dashboard():
    return render_template("admin.html", stats=assistant.get_analytics())

@app.route("/admin/upload", methods=["POST"])
@admin_required
def upload_policy():
    uploaded = request.files.get("document")
    if not uploaded or not uploaded.filename:
        flash("Choose a file first.", "error")
        return redirect(url_for("dashboard"))
    filename = secure_filename(uploaded.filename)
    ext = os.path.splitext(filename)[1].lower()
    if ext not in {".txt", ".md", ".json"}:
        flash("Supported formats: .txt, .md and .json", "error")
        return redirect(url_for("dashboard"))
    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    uploaded.save(path)
    try:
        if ext == ".json":
            assistant.import_policy_json(path)
        else:
            assistant.import_text_policy(filename, path)
        flash("Policy document uploaded and indexed successfully.", "success")
    except Exception as exc:
        flash(f"Could not import document: {exc}", "error")
    return redirect(url_for("dashboard"))

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "AI HR Policy Assistant"})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
