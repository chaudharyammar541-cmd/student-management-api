# Student Management API

A simple Python project to manage students in memory.

This is a learning project. It practises the basic backend jobs — creating, reading, updating, and deleting records — using a Python list of dictionaries.

## Features

- Add a student with an ID and name
- List all students
- Find one student by ID
- Update a student name by ID
- Delete a student by ID

## How to run

```bash
python students.py
```

## Example output

```text
[{'id': 1, 'name': 'Ammar Nadeem'}, {'id': 2, 'name': 'Ali Khan'}]
{'id': 2, 'name': 'Ali Khan'}
True
[{'id': 1, 'name': 'Ammar Nadeem'}, {'id': 2, 'name': 'Ali Ahmed'}]
True
[{'id': 2, 'name': 'Ali Ahmed'}]
```

## Tests

```bash
python -m unittest test_students.py
```

## What I learned

- Using lists and dictionaries to store records
- Writing small functions for each job
- Searching records by ID
- Updating and deleting records safely, with `True` / `False` results
- Returning `None` when a record is not found
- Writing simple automatic tests with `unittest`

## Status

Basic version complete, with tests.

## Next improvements

- Save students in a SQL database instead of memory
- Add courses and grades
- Turn the project into a REST API with FastAPI

---

By Ammar Nadeem — Software Engineering Student (5th Semester) @ UMT Lahore | Aspiring Backend Developer
