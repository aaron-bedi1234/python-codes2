habit_info = ("reading", True, 7, 20.5)
print(habit_info)
weeklyhabits = (1, 0, 1, 1, 0, 1, 1)
print(weeklyhabits)
print("total days tracked:", len(weeklyhabits))
print("day 1 status:", weeklyhabits[0])
print("day 4 status:", weeklyhabits[3])
firstthreedays = weeklyhabits[0:3]
print("first three days:", firstthreedays)
weekenddays = weeklyhabits[5:7]
print("weekend days:", weekenddays)
weeklyhabits = weeklyhabits + (1,)
print("after adding one more day:", weeklyhabits)
completed = weeklyhabits.count(1)
missed = weeklyhabits.count(0)
print("completed days:", completed)
print("missed days:", missed)
done = 0
not_done = 0
for i in range(0, len(weeklyhabits)):
    if weeklyhabits[i] == 1:
        done += 1
    else:
        not_done += 1
if done > not_done:
    print("great habit progress")
else:
    print("try to be more consistent")
print("")
print("weekly habit tracker")
print("habit name:", habit_info[0])
print("weekly record:", weeklyhabits)
print("completed:", done)
print("missed:", not_done)