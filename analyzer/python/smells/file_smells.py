from analyzer.python.utils import BaseVisitor


class FileSmells(BaseVisitor):

    def __init__(self):
        super().__init__()