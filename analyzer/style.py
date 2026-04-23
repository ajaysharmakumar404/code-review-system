# analyzer/style.py

import pycodestyle
from io import StringIO
import sys

def check_style(file_path):
    # Capture output
    old_stdout = sys.stdout
    sys.stdout = mystdout = StringIO()

    style = pycodestyle.StyleGuide()
    result = style.check_files([file_path])

    # Restore stdout
    sys.stdout = old_stdout

    output = mystdout.getvalue().splitlines()

    return {
        "total_errors": result.total_errors,
        "details": output
    }