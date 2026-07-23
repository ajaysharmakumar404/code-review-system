import ast


class LoopRules(ast.NodeVisitor):

    def __init__(self):
        self.issues = []