import ast

from analyzer.python.utils import BaseVisitor
from analyzer.python.models.issue import Issue


class FunctionRules(BaseVisitor):

    def __init__(self):

        super().__init__()

        self.functions = {}

        self.function_lengths = {}

        self.function_parameters = {}

    def visit_FunctionDef(self, node):

        # -----------------------------
        # Duplicate Function
        # -----------------------------
        if node.name in self.functions:

            self.add_issue(
                Issue(
                    category="Function",
                    rule="Duplicate Function",
                    severity="HIGH",
                    line=node.lineno,
                    message=f"Function '{node.name}' is defined multiple times.",
                    suggestion="Rename or remove duplicate function definitions."
                ).to_dict()
            )

        else:

            self.functions[node.name] = node.lineno
        
        parameter_count = len(node.args.args)

        self.function_parameters[node.name] = parameter_count

        if parameter_count > 5:

            self.add_issue(
                Issue(
                    category="Function",
                    rule="Too Many Parameters",
                    severity="MEDIUM",
                    line=node.lineno,
                    message=f"Function '{node.name}' has {parameter_count} parameters.",
                    suggestion="Reduce the number of parameters by grouping related data."
                ).to_dict()
            )

        if len(node.body) == 1:

            if isinstance(node.body[0], ast.Pass):

                self.add_issue(
                    Issue(
                        category="Function",
                        rule="Empty Function",
                        severity="LOW",
                        line=node.lineno,
                        message=f"Function '{node.name}' is empty.",
                        suggestion="Implement the function or remove it."
                    ).to_dict()
                ) 



        self.generic_visit(node)    

    def finalize(self):

        for function, length in self.function_lengths.items():

            if length > 40:

                self.add_issue(
                    Issue(
                        category="Function",
                        rule="Long Function",
                        severity="MEDIUM",
                        line=self.functions[function],
                        message=f"Function '{function}' contains {length} lines.",
                        suggestion="Split the function into smaller helper functions."
                    ).to_dict()
                )