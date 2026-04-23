import ast
import tokenize
from io import StringIO

class CodeMetrics:
    def __init__(self, code):
        self.code = code
        self.tree = ast.parse(code)

    def line_count(self):
        return len(self.code.splitlines())

    def function_count(self):
        return sum(isinstance(node, ast.FunctionDef) for node in ast.walk(self.tree))
    
    def token_count(self):
        tokens = list(tokenize.generate_tokens(StringIO(self.code).readline))
        return len(tokens)
    
    def complexity(self):
        score = 0
        for node in ast.walk(self.tree):
            if isinstance(node, (ast.If, ast.For, ast.While, ast.And, ast.Or)):
                score += 1

   
        if score > 5:
            score += 2

        return score        