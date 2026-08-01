from flask import Flask, render_template
from config import Config
from database.models import db, User
from flask import Flask, render_template, request, redirect, url_for
from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]
        print("========== REGISTER ==========")
        print("Name:", fullname)
        print("Email:", email)
        print("Password:", password)


        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered."

        # Create new user
        user = User(
            fullname=fullname,
            email=email
        )

        user.set_password(password)

        try:
             db.session.add(user)
             db.session.commit()
             print("✅ User saved successfully!")
             return redirect(url_for("home"))
        except Exception as e:
            db.session.rollback()
            print("❌ DATABASE ERROR:", e)
            return str(e)
        

    return render_template("register.html")
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        print("Email:", email)

        user = User.query.filter_by(email=email).first()

        print("User:", user)

        if user:
            print("Password Match:", user.check_password(password))

        if user and user.check_password(password):

            session["user_id"] = user.id
            session["user_name"] = user.fullname

            print("Login Successful")

            return redirect(url_for("dashboard"))

        else:
            print("Invalid Login")

            return "Invalid Email or Password"

    return render_template("login.html")
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html")
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)