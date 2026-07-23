import ast
import tokenize
from io import StringIO


class CyclomaticComplexityVisitor(ast.NodeVisitor):
    """
    Computes Cyclomatic Complexity.

    Complexity starts at 1 and increases for every decision point.
    """

    def __init__(self):
        self.complexity = 1

    def generic_visit(self, node):

        decision_nodes = (
            ast.If,
            ast.For,
            ast.AsyncFor,
            ast.While,
            ast.With,
            ast.AsyncWith,
            ast.Try,
            ast.ExceptHandler,
            ast.Assert,
            ast.IfExp,
            ast.Lambda,
            ast.Match if hasattr(ast, "Match") else tuple(),
        )

        if isinstance(node, decision_nodes):
            self.complexity += 1

        if isinstance(node, ast.BoolOp):
            self.complexity += len(node.values) - 1

        if isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            self.complexity += len(node.generators)

        super().generic_visit(node)


class CodeMetrics:

    def __init__(self, code):

        self.code = code
        self.lines = code.splitlines()

        try:
            self.tree = ast.parse(code)
            self.valid = True
        except SyntaxError:
            self.tree = None
            self.valid = False

    # --------------------------------------------------
    # Basic Metrics
    # --------------------------------------------------

    def line_count(self):
        return len(self.lines)

    def blank_line_count(self):
        return sum(1 for line in self.lines if line.strip() == "")

    def comment_count(self):

        count = 0

        for line in self.lines:

            stripped = line.strip()

            if stripped.startswith("#"):
                count += 1

        return count

    def token_count(self):

        try:
            tokens = list(
                tokenize.generate_tokens(StringIO(self.code).readline)
            )
            return len(tokens)

        except Exception:
            return 0

    # --------------------------------------------------
    # Function/Class Metrics
    # --------------------------------------------------

    def function_count(self):

        if not self.valid:
            return 0

        return sum(
            isinstance(node, ast.FunctionDef)
            for node in ast.walk(self.tree)
        )

    def class_count(self):

        if not self.valid:
            return 0

        return sum(
            isinstance(node, ast.ClassDef)
            for node in ast.walk(self.tree)
        )

    def method_count(self):

        if not self.valid:
            return 0

        methods = 0

        for node in ast.walk(self.tree):

            if isinstance(node, ast.ClassDef):

                methods += sum(
                    isinstance(child, ast.FunctionDef)
                    for child in node.body
                )

        return methods

    # --------------------------------------------------
    # Average Function Length
    # --------------------------------------------------

    def average_function_length(self):

        if not self.valid:
            return 0

        lengths = []

        for node in ast.walk(self.tree):

            if isinstance(node, ast.FunctionDef):

                if hasattr(node, "end_lineno"):

                    lengths.append(
                        node.end_lineno - node.lineno + 1
                    )

        if not lengths:
            return 0

        return round(sum(lengths) / len(lengths), 2)

    # --------------------------------------------------
    # Average Parameters
    # --------------------------------------------------

    def average_parameters(self):

        if not self.valid:
            return 0

        counts = []

        for node in ast.walk(self.tree):

            if isinstance(node, ast.FunctionDef):

                counts.append(len(node.args.args))

        if not counts:
            return 0

        return round(sum(counts) / len(counts), 2)

    # --------------------------------------------------
    # Documentation Coverage
    # --------------------------------------------------

    def docstring_coverage(self):

        if not self.valid:
            return 0

        funcs = [
            n for n in ast.walk(self.tree)
            if isinstance(n, ast.FunctionDef)
        ]

        if len(funcs) == 0:
            return 100

        documented = 0

        for func in funcs:

            if ast.get_docstring(func):
                documented += 1

        return round(
            documented / len(funcs) * 100,
            2
        )

    # --------------------------------------------------
    # Ratios
    # --------------------------------------------------

    def comment_ratio(self):

        total = self.line_count()

        if total == 0:
            return 0

        return round(
            self.comment_count() / total * 100,
            2
        )

    def blank_line_ratio(self):

        total = self.line_count()

        if total == 0:
            return 0

        return round(
            self.blank_line_count() / total * 100,
            2
        )

    # --------------------------------------------------
    # Cyclomatic Complexity
    # --------------------------------------------------

    def cyclomatic_complexity(self):

        if not self.valid:
            return 0

        visitor = CyclomaticComplexityVisitor()
        visitor.visit(self.tree)

        return visitor.complexity

    # --------------------------------------------------
    # Final Report
    # --------------------------------------------------

    def report(self):

        return {

            "lines": self.line_count(),

            "blank_lines": self.blank_line_count(),

            "comments": self.comment_count(),

            "functions": self.function_count(),

            "classes": self.class_count(),

            "methods": self.method_count(),

            "tokens": self.token_count(),

            "cyclomatic_complexity": self.cyclomatic_complexity(),

            "average_function_length":
                self.average_function_length(),

            "average_parameters":
                self.average_parameters(),

            "comment_ratio":
                self.comment_ratio(),

            "blank_line_ratio":
                self.blank_line_ratio(),

            "docstring_coverage":
                self.docstring_coverage()
        }