def update_order():
    chai_type = "Black Tea"
    def kitchen():
        nonlocal chai_type
        chai_type = "Elaichi Chai"
    kitchen()
    print(f"Updated chai type: {chai_type}")


update_order()  # Calling the function
