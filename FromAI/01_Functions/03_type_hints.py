# def paginate_items(items: list[str], page: int=1, page_size: int=10) -> dict[str, object]:
#     if page < 1:
#         page = 1
#     # page = 8, page_size = 15
#     # start = (page - 1) * page_size = (8 - 1) * 15 = 7 * 15 = 105
#     start = (page - 1) * page_size

#     # 105 + 15 = 120
#     end = start + page_size

#     return {
#         "page": page,
#         "page_size": page_size,
#         "total": len(items),
#         "data": items[start:end],
#     }


# print(paginate_items(["a", "b", "c", "d", "e", "f"], page=2, page_size=4))


# Quick Exercise 3
# Add clear type hints to a function find_user_by_email(users, email) that takes a list of user dictionaries (str keys and values) and an email string, returning the matching user dictionary or None if not found.
user_type = dict[str, str]
def find_user_by_email(users: list[user_type], email: str) -> user_type | None:
    for user in users:
        if user.get("email") == email:
            return user
    return None


user1 = {
    "username": "abc.123",
    "email": "abc.123@email.com"
}
user2 = {
    "username": "bca.132",
    "email": "bca.132@email.com"
}
user3 = {
    "username": "xyz.789",
    "email": "xyz.789@email.com"
}
print(find_user_by_email([user1, user2, user3], "ac.123@email.com"))
