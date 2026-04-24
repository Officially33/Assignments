import json
import os

FILENAME = "student_records.json"


def load_records():
    if os.path.exists(FILENAME):
        with open(FILENAME, 'r') as f:
            return json.load(f)
    return {}


def save_records(records):
    with open(FILENAME, 'w') as f:
        json.dump(records, f, indent=4)


def show_stats(records):
    if not records:
        print("\nNo records found to calculate statistics.")
        return
    
    scores = list(records.values())
    avg_score = sum(scores) / len(scores)
    high_score = max(scores)
    low_score = min(scores)

    print(f"\n--- Statistics ---")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Highest Score: {high_score}")
    print(f"Lowest Score:  {low_score}")


def main():
    records = load_records()
    
    while True:
        print("\n--- Student Score Tracker ---")
        print("1. Add Student & Score")
        print("2. View All Scores")
        print("3. Update Student Score")
        print("4. Delete Student Record")
        print("5. Calculate Statistics")
        print("6. Exit")
        
        choice = input("Select an option (1-6): ")

        if choice == '1':
            name = input("Enter student name: ")
            score = float(input("Enter score: "))
            records[name] = score
            save_records(records)
            print(f"Added {name}.")

        elif choice == '2':
            print("\n--- Current Records ---")
            for name, score in records.items():
                print(f"{name}: {score}")

        elif choice == '3':
            name = input("Enter name to update: ")
            if name in records:
                score = float(input("Enter new score: "))
                records[name] = score
                save_records(records)
                print("Record updated.")
            else:
                print("Student not found.")

        elif choice == '4':
            name = input("Enter name to delete: ")
            if records.pop(name, None):
                save_records(records)
                print("Record deleted.")
            else:
                print("Student not found.")

        elif choice == '5':
            show_stats(records)

        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()

