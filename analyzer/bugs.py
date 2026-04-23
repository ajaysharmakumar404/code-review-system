# analyzer/bugs.py

import ast

class BugDetector:
    def __init__(self, code):
        self.code = code
        self.tree = ast.parse(code)

    def detect(self):
        issues = []
        imports = []

        for node in ast.walk(self.tree):

            # 🔹 Detect duplicate imports
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    name = alias.name
                    if name in imports:
                        issues.append(f"Duplicate import detected: {name}")
                    else:
                        imports.append(name)

            # 🔹 Detect unsafe list assignment
            if isinstance(node, ast.Assign):
                if isinstance(node.targets[0], ast.Subscript):
                    issues.append("Possible unsafe index assignment, use append()")

        return list(set(issues))  # remove duplicates