# analyzer/smells.py

import ast

class CodeSmells:
    def __init__(self, code):
        self.code = code
        self.tree = ast.parse(code)

    def detect(self):
        smells = []

        # 🔹 Long file
        if len(self.code.splitlines()) > 50:
            smells.append("File too long, consider splitting")

        # 🔹 No functions
        func_count = sum(isinstance(n, ast.FunctionDef) for n in ast.walk(self.tree))
        if func_count == 0:
            smells.append("No modular structure (no functions found)")

        # 🔹 Hardcoded file path
        if "\\" in self.code or ":\\" in self.code:
            smells.append("Hardcoded file path detected")

        return smells