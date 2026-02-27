from flask import *
import sqlite3
import os
import secrets
import numpy as np
import pickle
from twilio_code import send_sms
from warnings import filterwarnings

filterwarnings("ignore")

# Load ML model
RF = pickle.load(open("RandomForest.pkl", "rb"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")


def get_db_connection():
    return sqlite3.connect(
        f"file:{DB_PATH}?mode=rwc",
        uri=True,
        check_same_thread=False
    )


# Create table if not exists
connection = get_db_connection()
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS user (
    name TEXT,
    password TEXT,
    mobile TEXT,
    email TEXT
)
""")

connection.commit()
connection.close()


app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        connection = get_db_connection()
        cursor = connection.cursor()

        name = request.form['name']
        password = request.form['password']

        cursor.execute(
            "SELECT * FROM user WHERE name = ? AND password = ?",
            (name, password)
        )
        result = cursor.fetchone()
        connection.close()

        if result:
            session['name'] = name
            return render_template('userlog.html')
        else:
            return render_template('signin.html', msg='Incorrect Credentials')

    return render_template('signin.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        connection = get_db_connection()
        cursor = connection.cursor()

        name = request.form['name']
        password = request.form['password']
        mobile = request.form['phone']
        email = request.form['email']

        cursor.execute(
            "INSERT INTO user VALUES (?, ?, ?, ?)",
            (name, password, mobile, email)
        )

        connection.commit()
        connection.close()

        return render_template('signin.html', msg='Registered Successfully')

    return render_template('signup.html')


@app.route('/offer', methods=['GET', 'POST'])
def offer():
    if request.method == 'POST':

        txt = request.form['message']
        username = session.get('name', '').upper()

        valid_users = ["MOHAN", "MOHITH", "KARTHIK", "KOUSHIK"]

        if username in valid_users:
            send_sms(username, txt, username.title())
            res = f"Offer Sent Successfully to {username.title()}"
        else:
            res = "User not registered for SMS"

        return render_template('userlog.html', res=res)

    return render_template('userlog.html')


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':

        data = request.form
        values = [int(data[key]) for key in data]

        arr = np.array([values])
        prediction = RF.predict(arr)[0]

        if prediction == 1:
            return render_template('userlog.html', result='Prediction: Churn')
        else:
            return render_template('userlog.html', result='Prediction: No Churn')

    return render_template('userlog.html')


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)