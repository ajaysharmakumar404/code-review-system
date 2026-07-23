# analyzer/python/utils/helpers.py

def safe_name(node):
    """
    Safely return the name of an AST node.
    """

    return getattr(node, "name", "<anonymous>")


def is_magic_method(name):
    """
    Check if a function is a Python magic method.
    """

    return (
        name.startswith("__")
        and name.endswith("__")
    )


def severity_order():
    """
    Standard severity ordering.
    """

    return {
        "INFO": 0,
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
        "CRITICAL": 4
    }