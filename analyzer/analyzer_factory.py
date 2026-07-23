from analyzer.python.analyzer import PythonAnalyzer
from analyzer.cpp.analyzer import CppAnalyzer


class AnalyzerFactory:

    @staticmethod
    def get_analyzer(language):

        if language == "python":
            return PythonAnalyzer()

        elif language == "cpp":
            return CppAnalyzer()

        raise ValueError(f"Unsupported language: {language}")