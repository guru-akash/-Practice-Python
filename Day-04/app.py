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

@app.route('/table_route')
def table_route():
    return render_template('student_table.html')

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


    return redirect('/table_route')  

@app.route('/show_data')
def show_data():
    db= db_connection()
    cursor = db.cursor()
    query = "select * from students"
    cursor.execute(query,) 
    student = cursor.fetchall()
    print(student)

    return render_template('student_table.html', data=student)

if __name__ == '__main__':
    app.run(debug=True)
