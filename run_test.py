from analyzer.metrics import CodeMetrics
from analyzer.suggestions import generate_suggestions
from analyzer.bugs import BugDetector
from analyzer.smells import CodeSmells
# Load test file
with open("test_code.py") as f:
    code = f.read()

metrics = CodeMetrics(code)

report = {
    "lines": metrics.line_count(),
    "functions": metrics.function_count(),
    "complexity": metrics.complexity(),
    "tokens": metrics.token_count()
}

# New modules
bugs = BugDetector(code).detect()
smells = CodeSmells(code).detect()

print("\n📊 REPORT:")
print(report)

print("\n🐞 BUGS:")
print(bugs)

print("\n⚠️ SMELLS:")
print(smells)

print("\n💡 SUGGESTIONS:")
print(generate_suggestions(report,bugs,smells))