# Bonus 5: turn a confidence score into a decision.
score = float(input("Confidence score (0 to 1)? "))

if not 0 <= score <= 1:
    print("Invalid score")
else:
    if score >= 0.9:
        print("High confidence")
    elif score >= 0.6:
        print("Medium confidence")
    else:
        print("Low confidence: ask a human to check")
    print("Show to user" if score >= 0.6 else "Hide answer")
