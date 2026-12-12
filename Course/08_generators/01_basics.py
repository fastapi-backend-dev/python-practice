"""
So in short, a generator is a function that returns an iterator that yields values one at a time,
allowing you to iterate over them without having to store the entire sequence in memory.
This can be useful for working with large datasets or streams of data.
"""

def serve_chai():
    yield "Cup 1: Masala Chai"
    yield "Cup 2: Ginger Chai"
    yield "Cup 3: Cardamom Chai"


chai = serve_chai()
# for cup in chai:
#     print(cup)


def get_chai_list():
    return ["Cup 1", "Cup 2", "Cup 3"]


def get_chai_generator():
    yield "Cup 1"
    yield "Cup 2"
    yield "Cup 3"


chai_gen = get_chai_generator()
# print(chai_gen)
print(next(chai_gen))
print(next(chai_gen))
print(next(chai_gen))
# print(next(chai_gen))  # This will raise StopIteration error since there are no more items to yield.
