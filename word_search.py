notes = [
    "The library is open from 9 am to 8 pm on weekdays.",
    "Hostel fees must be paid before 10 January.",
    "The robotics club meets every Friday in Lab 3.",
]
question = "When does the robotics club meet?"
question_words = set(question.lower().replace("?", "").split())

best_note = ""
best_score = 0
for note in notes:
    note_words = set(note.lower().replace(".", "").split())
    score = len(question_words & note_words)
    if score > best_score:
        best_score = score
        best_note = note

print("Best note:", best_note)
