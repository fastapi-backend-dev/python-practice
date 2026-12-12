def chai_customer():
    """
    A generator function that simulates a customer ordering chai.
    It uses the `yield` statement to pause and resume the generator's execution,
    allowing it to receive input from the caller. The generator will yield a welcome message
    and then wait for the customer to provide their order.
    Once the order is received, it will yield a confirmation message with the order details.

    order = yield is used to receive the customer's order when the generator is resumed.
    Here, the generator will pause at the `yield` statement and wait for the caller to send a value

    order = yield inside the while loop allows the generator to continuously receive new orders
    from the customer.
    It is different from the previous `yield` statement because it is inside a loop,
    allowing the generator to handle multiple orders in a single session.
    """
    print("Welcome!! What chai type would you like to order? ")
    order = yield
    while True:
        print(f"Your order for {order} has been received. Preparing your chai...")
        order = yield


stall = chai_customer()
next(stall)  # Start the generator and print the welcome message
# Here we are not reaching order = yield yet, so the generator is paused and waiting for the
# caller to send a value.

stall.send("Masala Chai")  # Send the order to the generator and resume its execution
stall.send("Ginger Chai")  # Send another order to the generator and resume its execution

# Workflow:
# 1. The generator is created and started with next(stall), which prints the welcome message.
# 2. The generator is paused at the first yield statement, waiting for the caller to send a value.
# 3. The caller sends the first order "Masala Chai" using stall.send("Masala Chai"),
#    which resumes the generator's execution.
# 4. The generator prints the confirmation message for the first order and pauses again at the next
#    yield statement.
# 5. The caller sends the second order "Ginger Chai" using stall.send("Ginger Chai"),
#    which resumes the generator's execution.
# 6. The generator prints the confirmation message for the second order and pauses again at the next
#    yield statement.
# 7. This process can continue indefinitely, allowing the customer to place multiple orders in a single
#    session.

# Interview Tip: When using `send()` with a generator, the first call to `next()` is necessary to
#                start the generator and reach the first `yield` statement. After that, you can
#                use `send()` to pass values into the generator and resume its execution.
