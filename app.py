from flask import Flask, render_template, request, redirect, session, flash
from flask_sqlalchemy import SQLAlchemy
import hashlib

app = Flask(__name__)
app.secret_key = "secretkey"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///skilltrack.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))

class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    user_id = db.Column(db.Integer)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    status = db.Column(db.String(100))
    user_id = db.Column(db.Integer)

class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(100))
    status = db.Column(db.String(100))
    user_id = db.Column(db.Integer)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(300))
    user_id = db.Column(db.Integer)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET","POST"])
def login():

    if request.method == "POST":

        action = request.form["action"]
        username = request.form["username"]
        password = hash_password(request.form["password"])

        if action == "register":

            existing = User.query.filter_by(username=username).first()

            if existing:
                flash("Username already exists","error")
                return redirect("/")

            user = User(
                username=username,
                password=password
            )

            db.session.add(user)
            db.session.commit()

            flash("Registered Successfully!","success")
            return redirect("/")

        elif action == "login":

            user = User.query.filter_by(
                username=username,
                password=password
            ).first()

            if user:
                session["user_id"] = user.id
                flash("Login Successful!","success")
                return redirect("/dashboard")

            flash("Invalid Username or Password","error")
            return redirect("/")

    return render_template("login.html")

@app.route("/dashboard", methods=["GET","POST"])
def dashboard():

    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]

    if request.method == "POST":

        action = request.form["action"]

        if action == "skill":

            skill = Skill(
                name=request.form["skill"],
                user_id=user_id
            )

            db.session.add(skill)

        elif action == "project":

            project = Project(
                title=request.form["project"],
                status=request.form["project_status"],
                user_id=user_id
            )

            db.session.add(project)

        elif action == "internship":

            internship = Internship(
                company=request.form["company"],
                status=request.form["intern_status"],
                user_id=user_id
            )

            db.session.add(internship)

        elif action == "note":

            note = Note(
                text=request.form["note"],
                user_id=user_id
            )

            db.session.add(note)

        db.session.commit()
        flash("Added Successfully!","success")
        return redirect("/dashboard")

    skills = Skill.query.filter_by(user_id=user_id).all()
    projects = Project.query.filter_by(user_id=user_id).all()
    internships = Internship.query.filter_by(user_id=user_id).all()
    notes = Note.query.filter_by(user_id=user_id).all()

    score = (
        len(skills)*10 +
        len(projects)*15 +
        len(internships)*20 +
        len(notes)*5
    )

    return render_template(
        "dashboard.html",
        skills=skills,
        projects=projects,
        internships=internships,
        notes=notes,
        score=score
    )

@app.route("/delete/<type>/<int:id>")
def delete(type,id):

    model_map = {
        "skill":Skill,
        "project":Project,
        "internship":Internship,
        "note":Note
    }

    model = model_map.get(type)

    if model:
        item = model.query.get(id)

        if item:
            db.session.delete(item)
            db.session.commit()

    flash("Deleted Successfully","error")
    return redirect("/dashboard")

@app.route("/logout")
def logout():

    session.clear()
    flash("Logged Out","success")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)