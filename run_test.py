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

print("\nREPORT:")
print(report)

print("\nBUGS:")
print(bugs)

print("\nSMELLS:")
print(smells)

print("\nSUGGESTIONS:")
print(generate_suggestions(report,bugs,smells))