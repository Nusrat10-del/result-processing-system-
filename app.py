from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_name TEXT,
                    student_id TEXT,
                    semester TEXT,
                    assignment INTEGER,
                    ct INTEGER,
                    midterm INTEGER,
                    final INTEGER,
                    gpa REAL
                )""")
    conn.commit()
    conn.close()

init_db()

def calculate_gpa(assignment, ct, midterm, final):
    total = assignment*0.1 + ct*0.1 + midterm*0.3 + final*0.5
    if total >= 80:
        return 4.00
    elif total >= 70:
        return 3.50
    elif total >= 60:
        return 3.00
    elif total >= 50:
        return 2.50
    else:
        return 0.00

@app.route('/')
def index():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM results")
    data = c.fetchall()
    conn.close()
    return render_template("index.html", data=data)

@app.route('/add', methods=['GET', 'POST'])
def add_marks():
    if request.method == 'POST':
        name = request.form['name']
        sid = request.form['sid']
        sem = request.form['sem']
        assignment = int(request.form['assignment'])
        ct = int(request.form['ct'])
        midterm = int(request.form['midterm'])
        final = int(request.form['final'])

        gpa = calculate_gpa(assignment, ct, midterm, final)

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("INSERT INTO results (student_name, student_id, semester, assignment, ct, midterm, final, gpa) VALUES (?,?,?,?,?,?,?,?)",
                  (name, sid, sem, assignment, ct, midterm, final, gpa))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template("add_marks.html")

@app.route('/result/<student_id>')
def result(student_id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM results WHERE student_id=?", (student_id,))
    result = c.fetchall()
    conn.close()
    return render_template("result.html", result=result)

if __name__ == '__main__':
    app.run(debug=True)
