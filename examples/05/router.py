message = input("You: ").lower()
if "password" in message:
    reply = "Please never share passwords. This was NOT sent to the AI."
elif "price" in message or "cost" in message:
    reply = "Our prices are on the pricing page."
elif message.endswith("?"):
    reply = "(this question goes to the AI model)"
else:
    reply = "Tell me more, or ask me a question."
print("Bot:", reply)
