# Bonus 3: turn seconds into hours, minutes and seconds.
seconds = 5000

hours = seconds // 3600              # 3600 seconds in an hour
minutes = seconds % 3600 // 60       # what is left after the hours, in whole minutes
rest = seconds % 60                  # what is left after the minutes

print(f"{seconds} seconds is {hours} h {minutes} min {rest} s")
