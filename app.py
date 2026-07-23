from flask import Flask, request, jsonify, render_template
from analyzer.analyzer_factory import AnalyzerFactory

import os
import ast
import tempfile

app = Flask(__name__, template_folder=os.path.join(os.getcwd(), "templates"))


# ---------------------------------------------------
# Remove Jupyter notebook commands
# ---------------------------------------------------
def clean_code(code):
    invalid_prefixes = ("!", "%")

    lines = code.splitlines()

    clean_lines = [
        line
        for line in lines
        if not line.strip().startswith(invalid_prefixes)
    ]

    return "\n".join(clean_lines)


# ---------------------------------------------------
# Home Page
# ---------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------------------------------------------
# Analyze API
# ---------------------------------------------------
@app.route("/analyze", methods=["POST"])
def analyze():

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    uploaded_file = request.files["file"]

    if uploaded_file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    # ------------------------------------------------
    # Detect Programming Language
    # ------------------------------------------------
    filename = uploaded_file.filename.lower()

    if filename.endswith(".py"):
        language = "python"

    elif filename.endswith((".cpp", ".cc", ".cxx", ".hpp", ".h")):
        language = "cpp"

    else:
        return jsonify({
            "error": "Unsupported File",
            "message": "Only Python and C++ files are currently supported."
        }), 400

    # ------------------------------------------------
    # Create Temporary File
    # ------------------------------------------------
    extension = os.path.splitext(filename)[1]

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=extension
    )

    path = temp.name
    temp.close()

    uploaded_file.save(path)

    try:

        with open(path, "r", encoding="utf-8") as f:
            code = f.read()

        code = clean_code(code)

        # ------------------------------------------------
        # Python Syntax Check Only
        # ------------------------------------------------
        if language == "python":

            try:
                ast.parse(code)

            except SyntaxError as e:

                return jsonify({
                    "error": "Syntax Error",
                    "message": e.msg,
                    "line": e.lineno,
                    "offset": e.offset
                }), 400

        # ------------------------------------------------
        # Get Appropriate Analyzer
        # ------------------------------------------------
        analyzer = AnalyzerFactory.get_analyzer(language)

        result = analyzer.analyze(
            code,
            path
        )

        return jsonify({

            "language": language,
            **result

        })

    except Exception as e:
        import traceback

        print("\n========== ERROR ==========")
        traceback.print_exc()
        print("===========================\n")

        raise

    finally:

        if os.path.exists(path):
            os.remove(path)


# ---------------------------------------------------
# Run Server
# ---------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)