# def add_tag_good(tag: str, tags: list[str] | None=None) -> list[str]:
#     result = list(tags) if tags is not None else []
#     result.append(tag)
#     return result


# print(add_tag_good("Python"))
# print(add_tag_good("React"))


def record_error(msg: str, history: dict[str, int] | None=None) -> dict[str, int]:
    if history is None:
        history = {}
    history[msg] = history.get(msg, 0) + 1
    return history

print(record_error("NameError"))
print(record_error("ValueError"))
