import ast


class DangerousApiRules(ast.NodeVisitor):

    def __init__(self):
        self.issues = []