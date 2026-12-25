grades = {"jake": 88, "j": 73, "mo": 95, "tk": 61, "nate": 83}
total = 0
for name in grades:
    total = total + grades[name]
average = total / len(grades)
print("class average:", average)
top_name = ""
top_score = 0
for name in grades:
    if grades[name] > top_score:
        top_name = name
        top_score = grades[name]
print("highest score:", top_name, top_score)
lookup = input("look up a student: ")
print("score:", grades.get(lookup, "not found"))
