command = input("Command? ")
match command:
    case "help":
        print("Commands: help, clear, quit")
    case "quit" | "exit":
        print("Goodbye!")
    case _:
        print(f"Unknown command: {command}")
