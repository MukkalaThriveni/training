from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="training"
    )

# Register Page
@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = request.form
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO users (name, email, password, dob, age, gender)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data["name"],
            data["email"],
            data["password"],
            data["dob"],
            data["age"],
            data["gender"]
        ))

        conn.commit()
        cursor.close()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["e"]
        password = request.form["p"]

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM users WHERE email=%s AND password=%s",
            (email, password)
        )
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            return render_template("index.html", name=user[0])
        else:
            return "Invalid Email or Password"

    return render_template("login.html")
@app.route('/quote', methods=['GET', 'POST'])
def index():
    quotes = []

    if request.method == 'POST':
        topic = request.form['topic']

        prompt = f"""
        Generate 5 short inspirational quotes about {topic}.
        Each quote should be on a new line.
        """

        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt
        )

        quotes = response.text.split("\n")

    return render_template('index.html', quotes=quotes)


if __name__ == "__main__":
    app.run(debug=True)