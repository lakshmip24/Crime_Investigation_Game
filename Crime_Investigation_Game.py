print("===================================")
print("     THE LAST CALL - SEASON 1")
print("===================================")

detective = input("Enter your name, Detective: ")
print("\nWelcome Detective", detective)
print("It is raining heavily tonight...")
print("At 11:57 PM, a call was made.")
print("At 12:00 AM, Arjun Malhotra was dead.")
print("-----------------------------------")

score = 0
mental_pressure = 0

# ACT 1 – Crime Scene
print("\nYou enter the penthouse.")
print("1. Examine the body")
print("2. Check the victim's phone")
print("3. Question the wife")

choice1 = input("Choose (1/2/3): ")

if choice1 == "1":
    print("\nYou notice a small injection mark on his neck.")
    print("This was NOT a natural death.")
    score = score + 1
elif choice1 == "2":
    print("\nThe last call was made at 11:57 PM.")
    print("The number is saved as 'Unknown'.")
    score = score + 1
elif choice1 == "3":
    print("\nThe wife says she was asleep.")
    print("But she avoids eye contact.")
    mental_pressure = mental_pressure + 1
else:
    print("You hesitate. Time is running.")

print("-----------------------------------")

# ACT 2 – Hidden Secrets
print("\nWhere do you go next?")
print("1. Search the kitchen")
print("2. Check the office laptop")
print("3. Inspect the balcony")

choice2 = input("Choose (1/2/3): ")

if choice2 == "1":
    print("\nYou find a poison vial in the trash.")
    score = score + 1
elif choice2 == "2":
    print("\nYou discover deleted financial fraud files.")
    score = score + 1
elif choice2 == "3":
    print("\nThe balcony door was locked from inside.")
    mental_pressure = mental_pressure + 1
else:
    print("You waste precious time.")

print("-----------------------------------")

# PSYCHOLOGICAL INTERROGATION MODE
print("\nYou decide to interrogate a suspect.")
print("Who do you interrogate?")
print("1. Wife (Riya)")
print("2. Partner (Kabir)")
print("3. Assistant (Dev)")

suspect = input("Choose (1/2/3): ")

if suspect == "1":
    print("\nYou stare at Riya silently.")
    print("She smiles nervously.")
    print("You say: 'The poison was homemade, wasn’t it?'")
    answer = input("She says: (yes/no): ")
    if answer == "no":
        print("Her voice trembles.")
        mental_pressure = mental_pressure + 1
    else:
        print("She remains calm.")
elif suspect == "2":
    print("\nKabir sweats when you mention money.")
    mental_pressure = mental_pressure + 1
elif suspect == "3":
    print("\nDev avoids your questions about the call.")
    mental_pressure = mental_pressure + 1

print("-----------------------------------")

# FINAL ACCUSATION
print("\nIt is time to make an arrest.")
print("Who killed Arjun?")
print("1. Riya (Wife)")
print("2. Kabir (Partner)")
print("3. Dev (Assistant)")

final_choice = input("Arrest (1/2/3): ")

print("\nRESULT:")
print("-----------------------------------")

# Hidden Clue Scoring System Logic

if final_choice == "1" and score >= 2:
    print("You solved the case!")
    print("Riya poisoned her husband for revenge.")
elif final_choice == "2" and score >= 2:
    print("Kabir is arrested.")
    print("But something feels incomplete...")
elif final_choice == "3" and score >= 2:
    print("Dev confesses under pressure.")
    print("But was he acting alone?")
else:
    print("The wrong person was arrested.")
    print("The real killer walks free.")

print("-----------------------------------")
print("Clue Score:", score)
print("Psychological Pressure Applied:", mental_pressure)
print("Season 1 Ends...")