def analyze_code(code: str):
    result = {}

    #Nested loops
    if(code.count("for")>=2):
        result["complexity_warning"] = "Nested loops detected"

    #Long code
    if len(code.split("\n")) > 50:
        result["length_warning"] = "Code is to long"

    #Too many variables
    if code.count("int") > 5:
        result["variable_warning"] = "Too many variables"

    #Debug prints
    if "print(" in code:
        result["debug_warning"] = "Remove debug prints"

    

    return result