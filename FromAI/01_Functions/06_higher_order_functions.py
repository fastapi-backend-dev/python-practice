# def plain_header(title: str) -> str:
#     return f"=== {title.upper()} ==="


# def markdown_header(title: str) -> str:
#     return f"## {title}"


# def build_report(title: str, lines: list[str], formatter):
#     header = formatter(title)
#     body = "\n".join(f"- {line}" for line in lines)
#     return f"{header}\n{body}"


# print(build_report("Sales", ["10 orders", "5 refunds"], markdown_header))


# Quick Exercise 5
# Create a dictionary OPERATORS mapping "add", "sub", and "mul" to
# small functions taking (a: float, b: float) -> float,
# and write apply_operation(op_name: str, a: float, b: float) -> float.
def add(a: float, b: float) -> float:
    return a + b

def sub(a: float, b: float) -> float:
    return a - b

def mul(a: float, b: float) -> float:
    return a * b

operators = {
    "add": add,
    "sub": sub,
    "mul": mul
}

def apply_operation(op_name: str, a: float, b: float) -> float:
    if op_name not in operators:
        raise ValueError(f"operator should be one of {list(operators.keys())}")
    result = operators[op_name](a, b)
    return result

print(apply_operation("mul", 21.3, 4.2))
print(apply_operation("power", 3, 2))
