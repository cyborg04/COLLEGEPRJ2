from flask import Flask, request,render_template,redirect, url_for,session,flash
from werkzeug.security import check_password_hash 
from models import db, User
from config import Config


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if "user_id" in session:
        return redirect(url_for('overview'))
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','')
        role = request.form.get('role','student')

        user  = User.query.filter_by(username=username, role=role).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['user-name'] = user.username
            session['user_role'] = user.role
            session['user_dept'] = user.dept
            session['user_init'] = user.initials

            flash(f"Welcome, {user.username}!", "success")

            if user.role == 'student':
                return redirect(url_for('students'))
            else:
                return redirect(url_for('overview'))
        else:
            flash("Invalid username or password. Please try again.", "danger")
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for('login'))

def  is_logged_in():
    return 'user_id' in session

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database tables created.")
    app.run(debug=True)
