import ast

from analyzer.python.smells.file_smells import FileSmells
from analyzer.python.smells.function_smells import FunctionSmells
from analyzer.python.smells.class_smells import ClassSmells
from analyzer.python.smells.complexity_smells import ComplexitySmells
from analyzer.python.smells.documentation_smells import DocumentationSmells


RULES = [

    FileSmells,
    FunctionSmells,
    ClassSmells,
    ComplexitySmells,
    DocumentationSmells

]


class CodeSmells:

    def __init__(self, code):

        self.code = code
        self.tree = ast.parse(code)

    def detect(self):

        issues = []

        for rule in RULES:

            visitor = rule()

            visitor.visit(self.tree)

            if hasattr(visitor, "finalize"):
                visitor.finalize()

            issues.extend(visitor.issues)

        return issues