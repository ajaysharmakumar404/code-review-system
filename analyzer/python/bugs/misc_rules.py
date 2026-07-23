import ast


class MiscRules(ast.NodeVisitor):

    def __init__(self):
        self.issues = []