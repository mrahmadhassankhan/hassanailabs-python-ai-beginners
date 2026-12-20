# Bonus 2: a model settings card, built with one triple-quoted f-string.
model = "gemini-2.5-flash"
temperature = 0.7
max_words = 120
persona = "a patient maths tutor"

card = f"""Model:       {model}
Temperature: {temperature:.2f}
Max words:   {max_words}
Persona:     {persona}"""
print(card)
