import random

# =========================
# GAME TITLE
# =========================

print("=" * 50)
print("            CROSSROADS - CAREER SIM")
print("=" * 50)
print("\nEvery choice shapes your future...\n")

# =========================
# PLAYER INFO
# =========================

name = input("Enter your name: ")

print("\nChoose your personality:")
print("1. Ambitious")
print("2. Creative")
print("3. Social")
print("4. Analytical")

personality = input("Choice: ")

# =========================
# STATS
# =========================

money = 1000
knowledge = 20
reputation = 10
energy = 100
stress = 0
innovation = 0

# Personality bonus
if personality == "1":
    money += 500
    personality_name = "Ambitious"
elif personality == "2":
    innovation += 20
    personality_name = "Creative"
elif personality == "3":
    reputation += 20
    personality_name = "Social"
elif personality == "4":
    knowledge += 20
    personality_name = "Analytical"
else:
    personality_name = "Unknown"

# =========================
# EVENTS
# =========================

events = [
    "exam",
    "startup",
    "network",
    "burnout",
    "hackathon"
]

def show_stats():
    print("\n--------------------")
    print("STATS:")
    print(f"Money: {money}")
    print(f"Knowledge: {knowledge}")
    print(f"Reputation: {reputation}")
    print(f"Energy: {energy}")
    print(f"Stress: {stress}")
    print(f"Innovation: {innovation}")
    print("--------------------\n")

# =========================
# EVENTS LOGIC
# =========================

def exam_event():
    global knowledge, energy, stress

    print("\n📚 EXAM WEEK!")
    print("1) Study all night")
    print("2) Sleep")
    print("3) Balanced")

    c = input("Choice: ")

    if c == "1":
        knowledge += 20
        energy -= 30
        stress += 20
        print("You studied hard and improved a lot.")
    elif c == "2":
        knowledge -= 10
        energy += 20
        stress -= 10
        print("You rested but lost some progress.")
    elif c == "3":
        knowledge += 10
        energy -= 10
        stress += 5
        print("Balanced effort worked okay.")
    else:
        print("Invalid choice! You wasted time doing nothing.")


def startup_event():
    # تم إضافة reputation هنا كـ global لمنع الـ Crash
    global innovation, money, stress, reputation

    print("\n🚀 Startup Opportunity!")
    print("1) Start now")
    print("2) Ignore")
    print("3) Share with team")

    c = input("Choice: ")

    if c == "1":
        innovation += 20
        money += 300
        stress += 10
        print("Your startup idea started growing!")
    elif c == "2":
        stress -= 5
        print("You missed the opportunity.")
    elif c == "3":
        innovation += 10
        reputation += 10
        print("Teamwork increased your reach.")
    else:
        print("Invalid choice! Opportunity missed.")


def network_event():
    global reputation, stress

    print("\n🤝 Networking Event!")
    print("1) Talk to everyone")
    print("2) Stay quiet")
    print("3) Focus on one person")

    c = input("Choice: ")

    if c == "1":
        reputation += 20
        print("You made many connections!")
    elif c == "2":
        stress += 10
        print("You felt isolated.")
    elif c == "3":
        reputation += 10
        print("One strong connection made.")
    else:
        print("Invalid choice! You stood in the corner awkwardly.")


def burnout_event():
    global energy, stress

    print("\n🔥 BURNOUT WARNING!")
    print("1) Rest")
    print("2) Push harder")
    print("3) Change routine")

    c = input("Choice: ")

    if c == "1":
        energy += 30
        stress -= 20
        print("You recovered.")
    elif c == "2":
        energy -= 30
        stress += 20
        print("You got worse.")
    elif c == "3":
        energy += 10
        stress -= 10
        print("You improved balance.")
    else:
        print("Invalid choice! Your stress remains the same.")


def hackathon_event():
    global innovation, knowledge, stress

    print("\n💻 Hackathon!")
    print("1) Join")
    print("2) Skip")

    c = input("Choice: ")

    if c == "1":
        innovation += 15
        knowledge += 10
        print("Great experience!")
    elif c == "2":
        stress -= 5
        print("You rested.")
    else:
        print("Invalid choice! You didn't participate.")


# =========================
# GAME LOOP
# =========================

years = ["Freshman", "Sophomore", "Junior", "Senior"]

for year in years:

    print("\n======================")
    print("YEAR:", year)
    print("======================")

    print("\nWhat do you want to do?")
    print("1) Study")
    print("2) Socialize")
    print("3) Rest")

    choice = input("Choice: ")

    if choice == "1":
        knowledge += 10
        energy -= 10
        stress += 5
        print("You focused on studying.")
    elif choice == "2":
        reputation += 10
        energy -= 10
        print("You built relationships.")
    elif choice == "3":
        energy += 15
        stress -= 10
        print("You rested well.")
    else:
        print("Invalid choice! You wasted a whole year doing nothing!")

    # Random event
    event = random.choice(events)

    print("\nEVENT:", event.upper())

    if event == "exam":
        exam_event()
    elif event == "startup":
        startup_event()
    elif event == "network":
        network_event()
    elif event == "burnout":
        burnout_event()
    elif event == "hackathon":
        hackathon_event()

    show_stats()

    # burnout check
    if energy <= 0:
        print("\n💀 You burned out completely and couldn't finish college!")
        break

# =========================
# ENDING
# =========================

print("\n======================")
print("FINAL RESULT")
print("======================")

score = (
    money +
    knowledge * 10 +
    reputation * 8 +
    innovation * 12
)

# تم تقديم الـ Burnout كأولوية في النهايات منطقياً
if stress > 80 or energy <= 0:
    ending = "💀 BURNOUT ENDING"
elif money > 5000 and reputation > 70:
    ending = "👑 CEO ENDING"
elif innovation > 70:
    ending = "🚀 STARTUP FOUNDER ENDING"
elif knowledge > 80:
    ending = "🔬 RESEARCHER ENDING"
else:
    ending = "💼 NORMAL SUCCESS ENDING"

print("Player:", name)
print("Personality:", personality_name)
print("Score:", score)
print("Ending:", ending)

print("\nThanks for playing CROSSROADS!")