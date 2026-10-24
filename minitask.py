def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")
    tasks.append(title.strip())
    return tasks

def count_tasks(tasks):
    return len(tasks)

def show_tasks(tasks):
    for number, title in enumerate(tasks, start=1):
        print(f"{number}. {title}")

if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Read chapter 1")
    add_task(tasks, "Practice Git")
    show_tasks(tasks)
    print("Task count:", count_tasks(tasks))