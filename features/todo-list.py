NAME = "To-do list"
def run():
    tasks = []
    while True:
        print("\n1. Add task  2. View tasks  3. Mark done  0. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            tasks.append({"title": input("Task: ").strip(), "done": False})
        elif choice == "2":
            for i, t in enumerate(tasks, 1):
                print(f"{i}. [{'x' if t['done'] else ' '}] {t['title']}")
            if not tasks:
                print("No tasks yet.")
        elif choice == "3":
            num = input("Task number: ").strip()
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                tasks[int(num) - 1]["done"] = True
            else:
                print("Invalid number.")
        elif choice == "0":
            return
        else:
            print("Invalid choice.")