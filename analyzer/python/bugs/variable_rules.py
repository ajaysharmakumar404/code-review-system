import builtins
import ast

from analyzer.python.utils import BaseVisitor
from analyzer.python.models.issue import Issue


class VariableRules(BaseVisitor):

    def __init__(self):

        super().__init__()

        # Variable -> First assignment line
        self.assigned = {}

        # Variable -> Number of assignments
        self.assignment_count = {}

        # Variables that are read
        self.used = set()

        # Global variables
        self.global_vars = set()

        # Nonlocal variables
        self.nonlocal_vars = set()

        # Python built-in names
        self.builtin_names = set(dir(builtins))

        # -------------------------
        # Track Assignments
        # -------------------------
    def visit_Assign(self, node):

        for target in node.targets:

            # ---------------------------------
            # Normal assignment
            # ---------------------------------
            if isinstance(target, ast.Name):

                if target.id not in self.assigned:
                    self.assigned[target.id] = target.lineno

                self.assignment_count[target.id] = (
                    self.assignment_count.get(target.id, 0) + 1
                )

                if target.id in self.builtin_names:

                    self.add_issue(
                        Issue(
                            category="Variable",
                            rule="Shadowing Built-in",
                            severity="MEDIUM",
                            line=target.lineno,
                            message=f"Variable '{target.id}' shadows Python built-in.",
                            suggestion=f"Rename '{target.id}'."
                        ).to_dict()
                    )

            # ---------------------------------
            # Tuple assignment
            # ---------------------------------
            elif isinstance(target, (ast.Tuple, ast.List)):

                for element in target.elts:

                    if isinstance(element, ast.Name):

                        if element.id not in self.assigned:
                            self.assigned[element.id] = element.lineno

                        self.assignment_count[element.id] = (
                            self.assignment_count.get(element.id, 0) + 1
                        )

        self.generic_visit(node)
    
    
    def visit_AnnAssign(self, node):

        if isinstance(node.target, ast.Name):

            # Store first assignment
            if node.target.id not in self.assigned:
                self.assigned[node.target.id] = node.lineno

            # Count assignments
            self.assignment_count[node.target.id] = (
                self.assignment_count.get(node.target.id, 0) + 1
            )

            # Built-in shadowing
            if node.target.id in self.builtin_names:

                self.add_issue(
                    Issue(
                        category="Variable",
                        rule="Shadowing Built-in",
                        severity="MEDIUM",
                        line=node.lineno,
                        message=f"Variable '{node.target.id}' shadows Python built-in.",
                        suggestion=f"Rename '{node.target.id}'."
                    ).to_dict()
                )

        self.generic_visit(node)

    def visit_AugAssign(self, node):

        if isinstance(node.target, ast.Name):

            # First assignment
            if node.target.id not in self.assigned:
                self.assigned[node.target.id] = node.lineno

            # Count assignments
            self.assignment_count[node.target.id] = (
                self.assignment_count.get(node.target.id, 0) + 1
            )

            # Augmented assignment also USES the variable
            self.used.add(node.target.id)

        self.generic_visit(node)
    # -------------------------
    # Track Variable Usage
    # -------------------------
    def visit_Name(self, node):

        if isinstance(node.ctx, ast.Load):
            self.used.add(node.id)

        self.generic_visit(node)

    # -------------------------
    # Global Variables
    # -------------------------
    def visit_Global(self, node):

        self.global_vars.update(node.names)

        self.generic_visit(node)

    # -------------------------
    # Nonlocal Variables
    # -------------------------
    def visit_Nonlocal(self, node):

        self.nonlocal_vars.update(node.names)

        self.generic_visit(node)

    # -------------------------
    # Final Analysis
    # -------------------------
    def finalize(self):

        print("\n========== Variable Rules ==========")
        print("Assigned:", self.assigned)
        print("Used:", self.used)
        print("Assignment Count:", self.assignment_count)
        print("====================================")

        unused = set(self.assigned.keys()) - self.used

        for variable in unused:

            self.add_issue(
                Issue(
                    category="Variable",
                    rule="Unused Variable",
                    severity="LOW",
                    line=self.assigned[variable],
                    message=f"Variable '{variable}' is assigned but never used.",
                    suggestion="Remove the variable or use it."
                ).to_dict()


                

            )

        # ------------------------------------------------
    # Global Variables
    # ------------------------------------------------
        for variable in self.global_vars:

            self.add_issue(
                Issue(
                    category="Variable",
                    rule="Global Variable",
                    severity="MEDIUM",
                    line=self.assigned.get(variable, 0),
                    message=f"Global variable '{variable}' is used.",
                    suggestion="Avoid global variables whenever possible."
                ).to_dict()
            )

    # ------------------------------------------------
    # Nonlocal Variables
    # ------------------------------------------------
        for variable in self.nonlocal_vars:

            self.add_issue(
                Issue(
                    category="Variable",
                    rule="Nonlocal Variable",
                    severity="MEDIUM",
                    line=0,
                    message=f"Nonlocal variable '{variable}' is used.",
                    suggestion="Consider redesigning the nested functions."
                ).to_dict()
            )   

        # ------------------------------------------------
        # Multiple Assignments
        # ------------------------------------------------
        for variable, count in self.assignment_count.items():
            if variable in unused:
                continue

            if count > 1:

                self.add_issue(
                    Issue(
                        category="Variable",
                        rule="Multiple Assignments",
                        severity="LOW",
                        line=self.assigned[variable],
                        message=f"Variable '{variable}' is assigned {count} times.",
                        suggestion="Consider reducing unnecessary reassignments."
                    ).to_dict()
                )    