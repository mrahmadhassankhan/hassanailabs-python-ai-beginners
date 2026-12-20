import re

line = "Label: billing (confidence 0.92)"
m = re.search(r"Label: (\w+) \(confidence ([\d.]+)\)", line)
print(m.group(1), float(m.group(2)))
print(re.search(r"Label: (?P<label>\w+)", line).group("label"))
print(re.sub(r"\d", "#", "PIN 1234"))
print(re.split(r"[,;]\s*", "red, green;blue,  black"))
print(re.findall(r"python", "Python and python", re.IGNORECASE))
html = "<b>bold</b> and <i>italic</i>"
print(re.findall(r"<.*>", html))
print(re.findall(r"<.*?>", html))
