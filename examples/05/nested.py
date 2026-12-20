logged_in = True
role = "admin"
if logged_in:
    if role == "admin":
        print("Welcome, admin.")
    else:
        pass  # nothing to do yet
else:
    print("Please log in.")
