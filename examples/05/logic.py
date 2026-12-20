age = 20
has_ticket = True
if age >= 18 and has_ticket:
    print("You can go in.")
if age < 13 or age > 65:
    print("Discount!")
if not has_ticket:
    print("Buy a ticket first.")
score = 72
label = "pass" if score >= 50 else "fail"
print(label)
