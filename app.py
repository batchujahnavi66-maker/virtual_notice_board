from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    conn = sqlite3.connect("notices.db")
    return conn

def create_table():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS notices(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        category TEXT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()


@app.route('/')
def home():

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM notices")

    notices = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        notices=notices
    )


@app.route('/add', methods=["GET","POST"])
def add():

    if request.method=="POST":

        title=request.form["title"]
        category=request.form["category"]
        message=request.form["message"]

        conn=connect_db()
        cur=conn.cursor()

        cur.execute(
        "INSERT INTO notices(title,category,message) VALUES(?,?,?)",
        (title,category,message)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template("add.html")


@app.route('/edit/<int:id>', methods=["GET","POST"])
def edit(id):

    conn=connect_db()
    cur=conn.cursor()

    if request.method=="POST":

        title=request.form["title"]
        category=request.form["category"]
        message=request.form["message"]

        cur.execute("""
        UPDATE notices
        SET title=?,category=?,message=?
        WHERE id=?
        """,(title,category,message,id))

        conn.commit()
        conn.close()

        return redirect('/')

    cur.execute(
    "SELECT * FROM notices WHERE id=?",
    (id,)
    )

    notice=cur.fetchone()

    conn.close()

    return render_template(
    "edit.html",
    notice=notice
    )


@app.route('/delete/<int:id>')
def delete(id):

    conn=connect_db()
    cur=conn.cursor()

    cur.execute(
    "DELETE FROM notices WHERE id=?",
    (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


if __name__=="__main__":
    app.run(debug=True)