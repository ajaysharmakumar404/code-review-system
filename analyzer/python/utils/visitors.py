# analyzer/python/utils/visitors.py

import ast


class BaseVisitor(ast.NodeVisitor):

    def __init__(self):

        self.issues = []

    def add_issue(
        self,
        issue
    ):

        self.issues.append(issue)

    def finalize(self):
        """
        Override if a rule needs
        post-processing.
        """
        pass