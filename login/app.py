# app.py

# Import flask module
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_mysqldb import MySQL
from flask_bcrypt import Bcrypt
import re

# Initialize Flask application
app = Flask(__name__)
bcrypt = Bcrypt(app)

# Set secret key
app.secret_key = 'xyzsdfg'

# Configure MySQL connection
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'olopcs'
app.config['MYSQL_DB'] = 'Aditya'

# Initialize MySQL
mysql = MySQL(app)

# Display flashed messages in HTML
@app.context_processor
def utility_processor():
    def get_flashed_messages(with_categories=False, category_filter=[]):
        return flask_get_flashed_messages(with_categories, category_filter)
    return dict(get_flashed_messages=get_flashed_messages)

# Create a function to create the booking table
def create_booking_table():
    try:
        cursor = mysql.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS booking (
                id INT AUTO_INCREMENT PRIMARY KEY,
                booking_date DATE,
                booking_time TIME,
                activity_name VARCHAR(255)
            )
        ''')
        mysql.connection.commit()
        return True
    except Exception as e:
        return str(e)
    finally:
        cursor.close()

# Route for index page (which includes login)
@app.route('/')
def index():
    return render_template('index.html')

# Login route
@app.route('/login', methods=['GET','POST'])
def login():
    message = ''
    if 'email' in request.form and 'password' in request.form:
        email = request.form['email']
        password = request.form['password']
        cursor = mysql.connection.cursor()
        try:
            cursor.execute('SELECT * FROM user WHERE email = %s', (email,))
            user = cursor.fetchone()
            if user and bcrypt.check_password_hash(user[3], password):  # Check hashed password
                session['loggedin'] = True
                session['userid'] = user[0]
                session['name'] = user[1]
                session['email'] = user[2]
                flash('Logged in successfully!', 'success')
                return redirect(url_for('user_profile'))
            else:
                message = 'Please enter correct email/password!'
                flash(message, 'danger')
        except Exception as e:
            flash('Error while processing login request.', 'danger')
        finally:
            cursor.close()
    return render_template('login.html')
    pass

# Logout route
@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))
    pass

# Signup route
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    message = ''
    if request.method == 'POST' and 'name' in request.form and 'password' in request.form and 'email' in request.form:
        userName = request.form['name']
        password = request.form['password']
        email = request.form['email']
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        cursor = mysql.connection.cursor()
        try:
            cursor.execute('SELECT * FROM user WHERE email = %s', (email,))
            account = cursor.fetchone()
            if account:
                message = 'Account already exists!'
            elif not re.match(r'[^@]+@[^@]+\.[^@]+', email):
                message = 'Invalid email address!'
            elif not userName or not password or not email:
                message = 'Please fill out the form!'
            else:
                cursor.execute('INSERT INTO user (name, email, password) VALUES (%s, %s, %s)', (userName, email, hashed_password))
                mysql.connection.commit()
                message = 'You have successfully registered!'
                flash(message, 'success')
                return redirect(url_for('login'))
        except Exception as e:
            flash('Error while processing signup request.', 'danger')
        finally:
            cursor.close()
    elif request.method == 'POST':
        message = 'Please fill out the form!'
    return render_template('signup.html', message=message)
    pass

# User profile route
@app.route('/user_profile')
def user_profile():
    return render_template('user.html')

# Book route
@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('index'))

    # Render the booking page template
    return render_template('book.html') 

# Route for book2
@app.route('/book2')
def book2():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('user_profile'))

    # Render the booking page template
    return render_template('book2.html')

# Route for book3
@app.route('/book3')
def book3():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('user_profile'))

    # Render the booking page template
    return render_template('book3.html')

# Route for book4
@app.route('/book4')
def book4():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('user_profile'))

    # Render the booking page template
    return render_template('book4.html')

# Route for book5
@app.route('/book5')
def book5():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('user_profile'))

    # Render the booking page template
    return render_template('book5.html')

# Route for book6
@app.route('/book6')
def book6():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('user_profile'))

    # Render the booking page template
    return render_template('book6.html')

# Route for book7
@app.route('/book7')
def book7():
    if request.method == 'POST':
        # Process the booking form submission here
        flash('Booking successful!', 'success')  # Flash message for successful booking
        return redirect(url_for('user_profile'))

    # Render the booking page template
    return render_template('book7.html')  

# Route to create booking table
@app.route('/create_booking_table')
def route_create_booking_table():
    result = create_booking_table()
    if result == True:
        flash('Booking table created successfully!', 'success')
    else:
        flash('Error creating booking table: ' + result, 'danger')
    return redirect(url_for('index'))

# Run the application
if __name__ == "__main__":
    import webbrowser
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True)

