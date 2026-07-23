from analyzer.python.metrics import CodeMetrics
from analyzer.python.bugs.detector import BugDetector
from analyzer.python.smells.detector import CodeSmells
from analyzer.python.style import check_style
from analyzer.python.suggestions import generate_suggestions


class PythonAnalyzer:

    def analyze(self, code, path):

        report = CodeMetrics(code).report()

        bugs = BugDetector(code).detect()

        smells = CodeSmells(code).detect()

        style = check_style(path)

        suggestions = generate_suggestions(
            report,
            bugs,
            smells
     )

        # style = check_style(path)

        result = {

            "report": report,

            "bugs": bugs,

            "smells": smells,

            "suggestions": suggestions,

            "style": style
        }
        
        return result