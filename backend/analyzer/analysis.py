def analyze_code(code: str):
    warnings = []
    lines = code.split("\n")

    if "for" in code and "for" in code.split("for", 1)[1]:
        warnings.append("Possible nested loop → high complexity")

    if len(lines) > 50:
        warnings.append("Code is too long")

    if code.count("int ") > 5:
        warnings.append("Too many variables declared")

    if "print(" in code:
        warnings.append("Remove debug print statements")

    return warnings   