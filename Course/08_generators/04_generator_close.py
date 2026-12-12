def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"


def imported_chai():
    yield "Matcha Chai"
    yield "Oolong Chai"


def full_chai():
    yield from local_chai()
    yield from imported_chai()


# for chai in full_chai():
#     print(chai)


# yield from can be used to delegate part of a generator's operations to another generator.
# In this example, the full_chai() generator yields values from both local_chai() and imported_chai()
# generators. When you iterate over full_chai(), it will yield all the chai types from both generators
# in order.
# Workflow:
# 1. The full_chai() generator is called, which starts executing.
# 2. It first calls local_chai(), which yields "Masala Chai" and "Ginger Chai".
# 3. After local_chai() is exhausted, full_chai() then calls imported_chai(), which yields
#    "Matcha Chai" and "Oolong Chai".
# 4. The iteration continues until all values from both generators have been yielded.

def chai_stall():
    try:
        order = yield "Welcome to the Chai Stall! What would you like to order?"
    except:
        print("Sorry, we are currently closed. Please come back later.")


chai_generator = chai_stall()
print(next(chai_generator))  # Start the generator and get the welcome message
# next(chai_generator)  # This will not print anything since the generator is waiting for input and has not been closed yet
chai_generator.close()  # Close the generator, which will trigger the exception handling

# next(chai_generator)  # This will raise StopIteration since the generator is closed

# Workflow:
# 1. The chai_stall() generator is called, which starts executing and yields the welcome message.
# 2. The next() function is called on the generator, which retrieves the welcome message.
# 3. The generator is then closed using the close() method, which raises a GeneratorExit exception
#    inside the generator. The exception is caught, and the message "Sorry, we are currently closed."
#    is printed.
# 4. Any further calls to next() on the closed generator will raise a StopIteration exception,
#    indicating that the generator has been closed and cannot yield any more values.
