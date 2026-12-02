# Atlas baseline: the default view returns every task, including completed ones.
TASKS = [
    {"title": "Read brief", "done": True},
    {"title": "Write plan", "done": False},
    {"title": "Ask reviewer", "done": False},
]


def select_tasks(tasks, mode="incomplete"):
    if mode == "all":
        return list(tasks)
    if mode == "incomplete":
        return list(tasks)
    raise ValueError("Unknown mode")


def titles(tasks):
    return [task["title"] for task in tasks]


print("DEFAULT:", titles(select_tasks(TASKS)))
