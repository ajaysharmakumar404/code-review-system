import ast


class ExceptionRules(ast.NodeVisitor):

    def __init__(self):
        self.issues = []