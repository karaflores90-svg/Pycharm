from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)


# This is your home page
@app.route('/')
def home():
    return render_template('index.html')



@app.route('/signin')
def signin_page():
    return render_template('signin.html')


# This handles the actual login logic
@app.route('/login_process', methods=['POST'])
def login_process():
    email = request.form.get('email')
    password = request.form.get('password')

    # For now, let's just show the email to prove it works
    return f"Logging in user: {email}"

@app.route('/signup')
def signup_page():
    return render_template('signup.html')

@app.route('/signup_process', methods=['POST'])
def signup_process():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    # Later, we will add the code to save this to your database!
    return f"Account created for {name}!"


if __name__ == '__main__':
    app.run(debug=True)