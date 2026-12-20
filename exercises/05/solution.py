# Exercise 5: a message router for an AI app
# Run: python check.py   (it types different messages for you)

message = input("You: ")

# Set reply with if, elif and else, in this order:
# 1. message is empty ("")                 -> "Please type a message."
# 2. message is longer than 200 characters -> "Too long: please shorten it."
# 3. the word "refund" is in message       -> "Routing you to billing."
# 4. anything else                         -> "Sending your message to the AI."
if message == "":
    reply = "Please type a message."
elif len(message) > 200:
    reply = "Too long: please shorten it."
elif "refund" in message:
    reply = "Routing you to billing."
else:
    reply = "Sending your message to the AI."

print(reply)
