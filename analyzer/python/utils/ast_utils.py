# analyzer/python/utils/ast_utils.py

import ast


def get_function_nodes(tree):

    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    ]


def get_class_nodes(tree):

    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.ClassDef)
    ]


def get_import_nodes(tree):

    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]


def get_call_nodes(tree):

    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
    ]


def get_assign_nodes(tree):

    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
    ]


def count_node_type(tree, node_type):

    return sum(
        isinstance(node, node_type)
        for node in ast.walk(tree)
    )