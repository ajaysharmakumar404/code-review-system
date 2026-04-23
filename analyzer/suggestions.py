def generate_suggestions(report,bugs,smells):
    tips = []
    #report
    if report["complexity"] > 10:
        tips.append("Reduce complexity by splitting functions")

    if report["lines"] > 200:
        tips.append("File too large, consider modularization")

    if report["functions"] == 0:
        tips.append("Break code into functions (load, preprocess, train)")
    if report["tokens"] > 500:
        tips.append("Code is large, consider splitting into smaller modules")
    
    #  Bugs → actionable
    for bug in bugs:
        if "Duplicate import" in bug:
            tips.append("Remove duplicate imports")
        elif "unsafe index" in bug:
            tips.append("Use append() instead of direct index assignment")

    #  Smells → actionable
    for smell in smells:
        if "Hardcoded file path" in smell:
            tips.append("Use relative paths or configuration files")
        elif "File too long" in smell:
            tips.append("Split code into modules for better maintainability")
        elif "No modular structure" in smell:
            tips.append("Break code into smaller reusable functions")

    return list(tips)