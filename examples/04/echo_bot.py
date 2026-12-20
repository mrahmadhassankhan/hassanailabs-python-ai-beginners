# An echo bot: the shape of every chatbot, with no AI yet.
print("EchoBot: Hi! Tell me something.")
message = input("You: ")
reply = f"You said '{message}', which has {len(message)} characters."
print("EchoBot:", reply)
