print("=== Ethiopian Tourism Recommendation Engine ===")
notes = []
while True:
    print("\\n1. Add note  2. Show notes  3. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        notes.append(input("Write a note: "))
    elif choice == "2":
        for number, note in enumerate(notes, 1):
            print(number, note)
        if not notes:
            print("No notes yet.")
    elif choice == "3":
        print("Keep improving your project!")
        break
    else:
        print("Invalid choice.")
