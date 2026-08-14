# Day 05 - Flask Student Management CRUD

## 📌 Project Overview

This project is a **Student Management System** built using **Python Flask and MySQL**.

In Day 05, the application is extended with complete **CRUD operations**:

* Create - Add Student
* Read - View Students
* Update - Edit Student
* Delete - Delete Student

---

## 🛠️ Technologies Used

* Python
* Flask
* MySQL
* HTML
* CSS
* Jinja2
* MySQL Connector

---

## 📂 Project Structure

```text
Day-05/
│
├── app.py
│
├── templates/
│   ├── student_registration.html
│   ├── student_table.html
│   └── student_edit.html
│
└── static/
    └── css/
        ├── student_registration.css
        ├── student_table.css
        └── student_edit.css
```

---

## 🔄 CRUD Operations

### 1. Create

Add a new student using the registration form.

```text
Student Form → Flask → MySQL INSERT
```

### 2. Read

Retrieve student records from MySQL and display them in a table.

```text
MySQL → Flask → HTML Table
```

### 3. Update

Edit an existing student's information and update the database.

```text
Edit Student → Flask → MySQL UPDATE
```

### 4. Delete

Delete a student record using the student's ID.

```text
Delete Student → Flask → MySQL DELETE
```

---

## 🗄️ Database

The project uses a MySQL database to store student information.

Example table:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(16),
    email VARCHAR(24),
    phone BIGINT,
    dob DATE,
    address VARCHAR(80),
    status INT DEFAULT 1
);
```

---

## 🎯 Learning Objectives

Through this project, I learned:

* Flask routing
* GET and POST methods
* `request.form`
* MySQL database connection
* INSERT query
* SELECT query
* UPDATE query
* DELETE query
* Dynamic URL parameters
* Jinja2 templates
* HTML forms
* CRUD operations
* Flask and MySQL integration

---

## 🚀 How to Run

Install Flask:

```bash
pip install flask
```

Install MySQL Connector:

```bash
pip install mysql-connector-python
```

Run the application:

```bash
python app.py
```

Then open the application in the browser:

```text
http://127.0.0.1:5000/
```

---

## 📚 Day 05 Summary

Day 05 focused on implementing **CRUD functionality** in a Flask Student Management System using MySQL.

This project helped me understand how a Flask backend communicates with a MySQL database to **create, read, update, and delete** student records.

