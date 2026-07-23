import ast

from analyzer.python.bugs.import_rules import ImportRules
from analyzer.python.bugs.variable_rules import VariableRules
from analyzer.python.bugs.function_rules import FunctionRules
from analyzer.python.bugs.exception_rules import ExceptionRules
from analyzer.python.bugs.loop_rules import LoopRules
from analyzer.python.bugs.dangerous_api_rules import DangerousApiRules
from analyzer.python.bugs.misc_rules import MiscRules


class BugDetector:

    def __init__(self, code):
        self.code = code
        self.tree = ast.parse(code)

    def detect(self):

        issues = []

        RULES = [

            ImportRules,
            VariableRules,
            FunctionRules,
            ExceptionRules,
            LoopRules,
            DangerousApiRules,
            MiscRules

        ]

        for rule in RULES:

            visitor = rule()
            visitor.visit(self.tree)
            if hasattr(visitor, "finalize"):
                visitor.finalize()

            issues.extend(visitor.issues)

        return issues