import json
import os

FILENAME = "tasks.json"


def load_tasks():

    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):

    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=4)


def main():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST APP ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit & Save")

        choice = input("Select an option: ")

        if choice == "1":

            title = input("Enter task: ")
            tasks.append({"title": title, "completed": False})
            print("Task added!")

        elif choice == "2":

            print("\nYOUR TASKS:")
            for i, task in enumerate(tasks):
                status = "✔" if task["completed"] else " "
                print(f"{i + 1}. [{status}] {task['title']}")

        elif choice == "3":

            idx = int(input("Enter task number to delete: ")) - 1
            if 0 <= idx < len(tasks):
                removed = tasks.pop(idx)
                print(f"Deleted: {removed['title']}")

        elif choice == "4":

            idx = int(input("Enter task number to complete: ")) - 1
            if 0 <= idx < len(tasks):
                tasks[idx]["completed"] = True
                print("Task marked as completed!")

        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break


if __name__ == "__main__":
    main()
