import ast


class AIReviewer(ast.NodeVisitor):

    def __init__(self):
        self.defined = set()
        self.used = set()

    # Detect Imports
    def visit_Import(self, node):
        for alias in node.names:
            self.defined.add(alias.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        for alias in node.names:
            self.defined.add(alias.name)
        self.generic_visit(node)

    # Detect Variables
    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Store):
            self.defined.add(node.id)

        elif isinstance(node.ctx, ast.Load):
            self.used.add(node.id)

        self.generic_visit(node)

    # Detect Long Functions
    def function_length(self, node):
        start_line = node.lineno
        end_line = node.body[-1].lineno
        length = end_line - start_line

        if length > 40:
            print(f"Function '{node.name}' is too long ({length} lines).")

    def visit_FunctionDef(self, node):
        self.function_length(node)
        self.generic_visit(node)

    # Report Unused Variables / Imports
    def report_unused(self):
        unused = self.defined - self.used

        for item in unused:
            print("Unused item:", item)


# Example Code Execution
code = """
import math
import os

def add(a,b):
    x = a+b
    return x
"""

tree = ast.parse(code)

reviewer = AIReviewer()

reviewer.visit(tree)

reviewer.report_unused()