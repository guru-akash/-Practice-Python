from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def db_connection():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='student'
    ) 
    return connection

@app.route('/')
def student_form():
    return render_template('student_registration.html')


@app.route('/store_data', methods=['POST'])
def store_data():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    dob = request.form['dob']
    address = request.form['address']

    db=db_connection()
    cursor = db.cursor()

    
    query = "INSERT INTO students (name, email, phone, dob, address) VALUES (%s, %s, %s, %s, %s)"
    values = (name, email, phone, dob, address)
    cursor.execute(query, values)
    db.commit()


    return redirect('/show_data')  

@app.route('/show_data')
def show_data():
    db= db_connection()
    cursor = db.cursor(dictionary=True)
    query = "select * from students"

    cursor.execute(query,) 
    students = cursor.fetchall()
    print(students)
    
    for student in students:
       if student["status"]==1:
            student["status"]="active"
       else:    
            student["status"]="inactive" 

           
    return render_template('student_table.html', data=students)

@app.route('/student_edit/<id>')
def student_edit_page(id):
    db = db_connection()
    cursor = db.cursor()
    query = "select * from students where id=%s"
    value = (id,)
    cursor.execute(query, value)
    student_id = cursor.fetchone()
    print(student_id)
    return render_template('student_edit.html', student_id = student_id)

@app.route('/update_student/<id>', methods=['POST'])
def update_student(id):
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    dob = request.form['dob']
    address = request.form['address']

    db=db_connection()
    cursor = db.cursor()

    
    query = "UPDATE students SET name=%s, email=%s, phone=%s, dob=%s, address=%s WHERE id=%s"
    values = (name, email, phone, dob, address, id)
    cursor.execute(query, values)
    db.commit()

    return redirect('/show_data')

@app.route('/delete_student/<id>')
def delete_student(id):
    db = db_connection()
    cursor = db.cursor()
    query = 'update students set status=0 where id=%s'
    values = (id,)
    cursor.execute(query, values)
    db.commit()

    return redirect('/show_data')

@app.route('/active_status/<id>')
def active_student(id):
    db=db_connection()
    cursor = db.cursor()
    query ="update students set status=1 where id=%s"
    value=(id,)
    cursor.execute(query, value)
    db.commit()

    return redirect('/show_data')

if __name__ == '__main__':
    app.run(debug=True)
