# Bonus 8: print the 3 best-scoring notes, best first.
notes = ["Python basics", "Cooking rice", "Lists and tuples", "Holiday plans", "Python loops"]
scores = [0.82, 0.05, 0.64, 0.10, 0.71]

best_scores = sorted(scores, reverse=True)[:3]
rank = 1
for score in best_scores:
    note = notes[scores.index(score)]    # find which note had this score
    print(f"{rank}. {note} ({score})")
    rank += 1
