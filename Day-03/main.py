from flask import Flask,render_template


app = Flask(__name__)

@app.route('/')
def student_registration():
    return render_template('student_registration.html')

@app.route('/table')
def student_table():
    return render_template('student_table.html')

if __name__ == '__main__':
    app.run(debug=True)
