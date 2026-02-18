from flask import Flask, render_template, request, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to something strong

# Load user data from a JSON file
def load_users():
    try:
        with open('users.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

# Save user data to the JSON file
def save_users(users):
    with open('users.json', 'w') as file:
        json.dump(users, file, indent=4)

def get_bot_response(user_input):
    user_input = user_input.lower()
    if "course" in user_input:
        return "We offer B.Tech, B.Sc, M.Tech, MBA, and more."
    elif "admission" in user_input:
        return "Admissions are open! You can apply online through our website."
    elif "apply offline" in user_input:
        return "Yes, you can visit the college admission office and fill out the form manually."
    elif "contact number" in user_input:
        return "You can call the college office at +91 8378858634."
    elif "eligibility criteria" in user_input:
        return "Eligibility depends on the course. For example, UG courses require 12th pass and PG courses require a bachelor's degree."
    elif "entrance exam" in user_input:
        return "Yes, some courses require an entrance exam while others are merit-based."
    elif "fees" in user_input or "fee" in user_input:
        return "The average annual fees are around ₹60,000 depending on the course."
    elif "installment facility" in user_input:
        return "Yes, fees can be paid in two or three installments."
    elif "scholarships" in user_input:
        return  "We offer scholarships based on merit and financial need. Apply through the scholarship portal."
    elif "hostel" in user_input:
        return "Yes, hostel facilities are available for both boys and girls."
    elif "location" in user_input or "address" in user_input:
        return "our college is located in Baramati,Maharashtra."
    elif "library" in user_input:
        return " We have a large library with 50,000 books and digital resources,with the capcity of 100 at a time sitting arrangement."
    elif "library timings" in user_input:
        return "The library is open from 9:00 AM to 6:00 PM on weekdays."
    elif "Sports" in user_input:
        return "We have a big playground with the facilities for cricket,football,kabaddi,basketball & indoor games."
    elif "nss" in user_input or "ncc" in user_input:
        return "Yes, we have both NSS and NCC units for students."
    elif "cultural activities" in user_input:
        return "Yes, we organize annual cultural fests, workshops, and seminars."
    elif "canteen" in user_input:
        return "our canteen serves a variety of Healthy & Hygienic food options."
    elif "placement" in user_input:
        return "Yes, we have a dedicated placement cell that works with top companies."
    else:
        return "Sorry, I couldn't understand that. Please ask about admissions, courses, fees, or facilities."

# ---------------- ROUTES ---------------- #

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        users = load_users()
        username = request.form['username']
        password = request.form['password']

        if username in users and users[username]['password'] == password:
            session['username'] = username
            return redirect(url_for('chat'))
        else:
            return "Invalid credentials. Try again."

    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        users = load_users()

        username = request.form.get('username')
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not name or not email or not password:
            return "Please fill out all fields."

        if username in users:
            return "Username already exists. Try a different one."

        users[username] = {
            "name": name,
            "email": email,
            "password": password
        }

        save_users(users)
        return redirect(url_for('login'))

    # If request is GET, render signup form
    return render_template('signup.html')


@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        user_input = request.form['user_input']
        bot_reply = get_bot_response(user_input)
        return bot_reply  # Returned to frontend JavaScript (as plain text)

    return render_template('chat.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
