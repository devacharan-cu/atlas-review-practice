# Atlas task selector (practice repository)

Isolated practice repository for the Kalvium "Code Review Awareness & Professional
Contribution via PR" assignment. Dummy records only.

`atlas.py` selects which tasks the Atlas view shows.

Run with Python 3.11 or newer from the project root:

```
python atlas.py
```

## Views

- **Default view** (`select_tasks(tasks)`, same as `mode="incomplete"`): returns only
  unfinished tasks (`done` is `False`), in their original order.
  With the dummy data: `Write plan`, `Ask reviewer`.
- **All view** (`select_tasks(tasks, "all")`): returns every task, completed and
  unfinished, in their original order. Use this to see completed tasks.
  With the dummy data: `Read brief`, `Write plan`, `Ask reviewer`.
- Completed tasks are only **hidden** from the default view. No record is deleted or
  changed: selection returns a new list and leaves the stored tasks as they were.
- An empty task list returns `[]`. Any other mode raises `ValueError`.

Running `python atlas.py` runs four checks and ends with
`REVIEW FOLLOW-UP: 4 checks passed`.
