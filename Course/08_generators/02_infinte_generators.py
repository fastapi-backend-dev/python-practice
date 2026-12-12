def infinite_chai():
    """
    An infinite generator that yields an unlimited number of chai refills.
    yield is used to produce a new refill each time the generator is called.
    It pauses the state of the generator between calls, allowing it to continue from where it left off.
    Hence, it can produce an infinite number of refills without running out of memory or
    crashing the program.
    """
    count = 1
    while True:
        yield f"Refill #{count}"
        count += 1


user1 = infinite_chai()   # Create a generator object for user1
user2 = infinite_chai()   # Create a generator object for user2

# Demonstrating the infinite generator by fetching a few refills for each user
# Here we are using a for loop to get the next refill for each user multiple times.
# Here we are not getting infinite refills for each user, but just a few to demonstrate
# the functionality of the infinite generator.
# Because the generator is infinite, we can loop through it as many times as we want,
# and it will keep yielding new values.
for _ in range(5):
    print(next(user1))

print("-------------------------------------------------------------------------------")

# Now we will demonstrate the infinite generator for user2, which is a separate instance of the 
# generator.
# Since user2 is a separate instance, it will start yielding refills from the beginning,
# independent of user1.
for _ in range(8):
    print(next(user2))


# Interview Tip:
# When using infinite generators, it's important to be cautious about how many times you call
# `next()` on them. Since they can yield values indefinitely, you should ensure that your code
# has a clear stopping condition or limit the number of iterations to avoid running into an
# infinite loop.
