def generate_suggestions(report, bugs, smells):

    tips = []

    # ------------------------------------
    # Metrics Suggestions
    # ------------------------------------
    if report["cyclomatic_complexity"] > 15:
        tips.append(
            "High cyclomatic complexity detected. Split complex functions into smaller reusable functions."
        )

    elif report["cyclomatic_complexity"] > 8:
        tips.append(
            "Moderate complexity detected. Consider simplifying conditional logic."
        )

    if report["lines"] > 300:
        tips.append(
            "Large file detected. Consider splitting it into multiple modules."
        )

    if report["functions"] == 0:
        tips.append(
            "No functions found. Organize your code into reusable functions."
        )

    if report["docstring_coverage"] < 50:
        tips.append(
            "Add more docstrings to improve documentation and maintainability."
        )

    if report["comment_ratio"] < 5:
        tips.append(
            "Consider adding comments to explain complex logic."
        )

    if report["average_function_length"] > 30:
        tips.append(
            "Functions are becoming long. Consider breaking them into smaller functions."
        )

    # ------------------------------------
    # Bug Suggestions
    # ------------------------------------
    for bug in bugs:

        rule = bug.get("rule", "")
        message = bug.get("message", "").lower()

        if rule == "Unused Variable":
            tips.append("Remove unused variables or use them where appropriate.")

        elif rule == "Shadowing Built-in":
            tips.append("Rename variables that shadow Python built-in functions.")

        elif rule == "Multiple Assignments":
            tips.append("Reduce unnecessary reassignment of variables.")

        elif rule == "Duplicate Import":
            tips.append("Remove duplicate imports.")

        elif rule == "Duplicate Function":
            tips.append("Rename or remove duplicate function definitions.")

        elif rule == "Mutable Default Argument":
            tips.append("Use None instead of mutable default arguments.")

        elif rule == "Bare Except":
            tips.append("Catch specific exceptions instead of using a bare except block.")

        elif rule == "Empty Except":
            tips.append("Handle exceptions properly instead of silently ignoring them.")

        elif "eval" in message:
            tips.append("Avoid eval(); it is a security risk.")

        elif "exec" in message:
            tips.append("Avoid exec(); consider safer alternatives.")

        elif "infinite loop" in message:
            tips.append("Ensure loops have a valid termination condition.")

    # ------------------------------------
    # Smell Suggestions
    # ------------------------------------
    for smell in smells:

        rule = smell.get("rule", "")
        message = smell.get("message", "").lower()

        if rule == "Long File":
            tips.append("Split the file into smaller modules.")

        elif rule == "Long Function":
            tips.append("Break long functions into smaller reusable functions.")

        elif rule == "Large Class":
            tips.append("Consider dividing large classes into smaller classes.")

        elif rule == "Deep Nesting":
            tips.append("Reduce nesting by using guard clauses or helper methods.")

        elif rule == "Magic Number":
            tips.append("Replace magic numbers with named constants.")

        elif "hardcoded file path" in message:
            tips.append("Use relative paths or configuration files.")

    return sorted(set(tips))