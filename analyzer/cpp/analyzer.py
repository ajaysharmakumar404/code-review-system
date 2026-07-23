from analyzer.cpp.metrics import CppMetrics
from analyzer.cpp.bugs import CppBugDetector
from analyzer.cpp.smells import CppCodeSmells
from analyzer.cpp.style import check_style
from analyzer.cpp.suggestions import generate_suggestions


class CppAnalyzer:

    def analyze(self, code, path):

        metrics = CppMetrics(code)

        report = metrics.report()

        bugs = CppBugDetector(code).detect()

        smells = CppCodeSmells(code).detect()

        suggestions = generate_suggestions(
            report,
            bugs,
            smells
        )

        style = check_style(path)

        return {

            "report": report,

            "bugs": bugs,

            "smells": smells,

            "suggestions": suggestions,

            "style": style
        }