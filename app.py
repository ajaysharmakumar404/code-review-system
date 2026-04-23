# app.py

from flask import Flask, request, jsonify
from analyzer.metrics import CodeMetrics
from analyzer.bugs import BugDetector
from analyzer.smells import CodeSmells
from analyzer.suggestions import generate_suggestions
from analyzer.style import check_style
from flask import Flask, request, jsonify, render_template
import os

app = Flask(__name__, template_folder=os.path.join(os.getcwd(), "templates"))

# -------------------------------
# 🔹 Clean code (remove notebook commands)
# -------------------------------
def clean_code(code):
    invalid_prefixes = ("!", "%")
    lines = code.splitlines()
    clean_lines = [
        line for line in lines
        if not line.strip().startswith(invalid_prefixes)
    ]
    return "\n".join(clean_lines)

# -------------------------------
# 🔹 API Endpoint
# -------------------------------
@app.route("/analyze", methods=["POST"])
def analyze():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    path = "temp.py"
    file.save(path)

    with open(path, "r") as f:
        code = f.read()

    code = clean_code(code)

    # Metrics
    metrics = CodeMetrics(code)
    report = {
        "lines": metrics.line_count(),
        "functions": metrics.function_count(),
        "complexity": metrics.complexity(),
        "tokens": metrics.token_count()
    }

    # Analysis
    bugs = BugDetector(code).detect()
    smells = CodeSmells(code).detect()
    suggestions = generate_suggestions(report, bugs, smells)

    # Style
    style = check_style(path)

    return jsonify({
        "report": report,
        "bugs": bugs,
        "smells": smells,
        "suggestions": suggestions,
        "style": style
    })

@app.route("/")
def home():
    print("🔥 HOME ROUTE CALLED")
    return render_template("index.html")
# 🔹 Run server
if __name__ == "__main__":
    app.run(debug=True)