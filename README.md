# 📝 Task Tracker CLI

A simple command-line application built with Python to track and manage tasks efficiently.
This project uses a JSON file for data storage and supports multiple task operations.

---

## 🔗 Project Repository

👉 https://github.com/Earltzy/Task-Tracker-CLI

---

## 🚀 Features

* ➕ Add tasks
* ✏️ Update tasks
* ❌ Delete tasks
* 🔄 Mark tasks as:

  * `todo`
  * `in-progress`
  * `done`
* 📋 List all tasks
* 📊 Filter tasks by status
* 🎨 Colored CLI output

---

## 📦 Requirements

* Python 3 installed
* Command Prompt / Terminal

---

## ⚙️ How to Run

1. Download or clone the repository
2. Open terminal in the project folder
3. Run commands using:

```bash
python task_cli.py <command>
```

---

## ▶️ Usage

### ➕ Add a task

```bash
python task_cli.py add "Buy groceries"
```

---

### 📋 List all tasks

```bash
python task_cli.py list
```

---

### 📊 List tasks by status

```bash
python task_cli.py list done
python task_cli.py list todo
python task_cli.py list in-progress
```

---

### ✏️ Update a task

```bash
python task_cli.py update 1 "Buy groceries and cook dinner"
```

---

### ❌ Delete a task

```bash
python task_cli.py delete 1
```

---

### 🔄 Mark task as in progress

```bash
python task_cli.py mark-in-progress 1
```

---

### ✅ Mark task as done

```bash
python task_cli.py mark-done 1
```

---

## 🗂️ Data Storage

All tasks are stored in:

```
tasks.json
```

This file is automatically created when the program runs.

---

## 📌 Task Structure

```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "todo",
  "createdAt": "2026-04-23T12:00:00",
  "updatedAt": "2026-04-23T12:00:00"
}
```

---

## 🎨 Color Legend

* 🟢 Green → Done
* 🟡 Yellow → In Progress
* 🔵 Cyan → Todo

---

## ⚠️ Notes

* Run commands in the same folder as `task_cli.py`
* Task IDs are automatically generated
* Invalid commands will show an error message

---

## 🧠 Future Improvements

* 🔎 Search functionality
* 📊 Task statistics
* 🏷️ Priority system
* ⏰ Due dates

---

## 👨‍💻 Author

Earl F ✨

---

## 💬 Feedback

Feel free to improve or expand this project!
