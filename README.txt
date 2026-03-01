=============================== CLI TASK MANAGER (PYTHON) ===============================


Project Overview

This is a Command-Line Interface (CLI) based Task Manager built using
Python. The application allows users to manage tasks with persistent
storage using JSON and file handling.

The program demonstrates structured logic design, file management, JSON
serialization/deserialization, and state persistence.

Features

1.  Add Task
    -   Auto-generated unique ID
    -   Title
    -   Description (optional)
    -   Priority (High / Medium / Low)
    -   Due Date
    -   Status (default: pending)
2.  View Tasks
    -   Displays all stored tasks
    -   Shows ID, Title, Description, Priority, Due Date, and Status
3.  Mark Task as Completed
    -   Update task status from pending to Completed
4.  Edit Task
    -   Modify: • Title • Description • Priority • Due Date
5.  Delete Task
    -   Remove a task using its ID
    -   Confirmation required before deletion
6.  Task Statistics
    -   Total number of tasks
    -   Number of completed tasks
    -   Number of pending tasks
    -   Completion rate (percentage)
7.  Animated Exit
    -   Simple loading animation before program termination

Technical Concepts Used

-   Functions and modular structure
-   File handling (read, write, append modes)
-   JSON serialization (json.dumps)
-   JSON deserialization (json.loads)
-   Safe file rewriting pattern
-   Auto-incrementing ID system using a separate ID file
-   Input handling and validation
-   Loop control and conditional logic

File Structure

main.py -> Main application file data.txt -> Stores task data (JSON
format, line-by-line) ID.txt -> Stores last generated task ID readme.txt
-> Project documentation

How Data Is Stored

Each task is stored as a JSON object on a new line in data.txt.

Example:

{“ID”: 1, “Title”: “Study”, “Description”: “Math revision”, “Priority”:
“High”, “Due Date”: “12-03-2026”, “Status”: “pending”}

This allows safe parsing and rewriting of individual tasks.

How to Run

1.  Make sure Python 3.10+ is installed.

2.  Navigate to the project directory.

3.  Run:

    python main.py

4.  Follow the on-screen menu options.

Learning Outcomes

-   Understanding persistent storage in CLI applications
-   Managing structured data using JSON
-   Handling edge cases (empty files, invalid inputs)
-   Implementing CRUD operations in a file-based system
-   Designing a complete multi-feature console application

Author

Developed as a hands-on learning project to strengthen Python
fundamentals, file handling, and application logic design.

=============================== End of Documentation
===============================
