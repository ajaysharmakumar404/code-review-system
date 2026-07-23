import ast

from analyzer.python.models.issue import Issue


class ImportRules(ast.NodeVisitor):

    def __init__(self):

        self.issues = []

        # Track imports
        self.imports = {}
        self.aliases = {}
        self.used_names = set()

        self.function_depth = 0

    # -------------------------
    # Track name usage
    # -------------------------
    def visit_Name(self, node):

        self.used_names.add(node.id)

        self.generic_visit(node)

    # -------------------------
    # import x
    # -------------------------
    def visit_Import(self, node):

        for alias in node.names:

            name = alias.name

            imported_name = alias.asname if alias.asname else name.split(".")[0]

            # Duplicate import
            if name in self.imports:

                self.issues.append(
                    Issue(
                        category="Import",
                        rule="Duplicate Import",
                        severity="Medium",
                        line=node.lineno,
                        message=f"Duplicate import '{name}'.",
                        suggestion="Remove duplicate import."
                    ).to_dict()
                )

            else:

                self.imports[name] = imported_name

            # Duplicate alias
            if alias.asname:

                if alias.asname in self.aliases:

                    self.issues.append(
                        Issue(
                            category="Import",
                            rule="Duplicate Alias",
                            severity="Medium",
                            line=node.lineno,
                            message=f"Alias '{alias.asname}' is already used.",
                            suggestion="Choose a different alias."
                        ).to_dict()
                    )

                else:

                    self.aliases[alias.asname] = name

            # Import inside function
            if self.function_depth > 0:

                self.issues.append(
                    Issue(
                        category="Import",
                        rule="Import Inside Function",
                        severity="Low",
                        line=node.lineno,
                        message=f"Import '{name}' inside a function.",
                        suggestion="Move imports to module level when possible."
                    ).to_dict()
                )

        self.generic_visit(node)

    # -------------------------
    # from x import y
    # -------------------------
    def visit_ImportFrom(self, node):

        module = node.module or ""

        # Relative import
        if node.level > 0:

            self.issues.append(
                Issue(
                    category="Import",
                    rule="Relative Import",
                    severity="Low",
                    line=node.lineno,
                    message="Relative import detected.",
                    suggestion="Use absolute imports if possible."
                ).to_dict()
            )

        for alias in node.names:

            # Wildcard import
            if alias.name == "*":

                self.issues.append(
                    Issue(
                        category="Import",
                        rule="Wildcard Import",
                        severity="High",
                        line=node.lineno,
                        message=f"Wildcard import from '{module}'.",
                        suggestion="Import only required members."
                    ).to_dict()
                )

            fullname = f"{module}.{alias.name}"

            if fullname in self.imports:

                self.issues.append(
                    Issue(
                        category="Import",
                        rule="Duplicate Import",
                        severity="Medium",
                        line=node.lineno,
                        message=f"Duplicate import '{fullname}'.",
                        suggestion="Remove duplicate import."
                    ).to_dict()
                )

            else:

                self.imports[fullname] = alias.name

        self.generic_visit(node)

    # -------------------------
    # Track nested imports
    # -------------------------
    def visit_FunctionDef(self, node):

        self.function_depth += 1

        self.generic_visit(node)

        self.function_depth -= 1

    # -------------------------
    # Final checks
    # -------------------------
    def report_unused_imports(self):

        for module, imported_name in self.imports.items():

            if imported_name not in self.used_names:

                self.issues.append(
                    Issue(
                        category="Import",
                        rule="Unused Import",
                        severity="Low",
                        line=0,
                        message=f"'{module}' is imported but never used.",
                        suggestion="Remove the unused import."
                    ).to_dict()
                )

    # -------------------------
    # Called automatically
    # -------------------------
    def visit_Module(self, node):

        self.generic_visit(node)

        self.report_unused_imports()