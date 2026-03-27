def analyze_code(code: str):
    warnings = []
    lines = code.split("\n")

    # Naive nested loop detection
    if "for" in code and "for" in code.split("for", 1)[1]:
        warnings.append("Possible nested loop → high complexity")

    # Long code check
    if len(lines) > 50:
        warnings.append("Code is too long")

    # Too many variables (C-style check)
    if code.count("int ") > 5:
        warnings.append("Too many variables declared")

    # Debug prints
    if "print(" in code:
        warnings.append("Remove debug print statements")

    return warnings