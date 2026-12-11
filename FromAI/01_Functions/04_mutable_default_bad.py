def add_tag_bad(tag: str, tags: list[str]= []) -> list[str]:
    tags.append(tag)
    return tags


print(add_tag_bad("Python"))
print(add_tag_bad("React"))
