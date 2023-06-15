print("=== Afaan Oromo Text Dataset Organizer ===")
records = []
while True:
    print("\\n1. Add  2. View  3. Remove  4. Quit")
    choice = input("Choose: ").strip()
    if choice == "1":
        records.append(input("Record: ").strip())
    elif choice == "2":
        for number, item in enumerate(records, 1):
            print(number, "-", item)
        if not records:
            print("No records yet.")
    elif choice == "3":
        try:
            number = int(input("Number to remove: "))
            if 1 <= number <= len(records):
                records.pop(number - 1)
            else:
                print("Number out of range.")
        except ValueError:
            print("Enter a whole number.")
    elif choice == "4":
        break
    else:
        print("Choose 1, 2, 3, or 4.")
