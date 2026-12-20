def build_prompt(topic, words):
    intro = "Explain " + topic
    limit = f" in {words} words."
    breakpoint()
    return intro + limit


print(build_prompt("pdb", 20))
