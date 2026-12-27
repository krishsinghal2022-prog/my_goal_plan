import keyword

name = input("what is your name?")
goal = input("whats a skill you want to improve?")
month = input("By which month do you want to acheive it?")

daily_minutes = 40
print("\n MY PERSONAL GOAL PLAN \n")

print("Name: ",name)
print("goal: ",goal)
print("month: ",month )
print("daily minutes: ",daily_minutes)

print("status:", end=" ")
print("not started")

print("reminder",end="-")
print("practise every day")

print("In one sentence:")

print(name, "wants to improve", goal,
      "by practising", daily_minutes, "minutes every day until",month)

print(keyword.kwlist)