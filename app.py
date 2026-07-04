import os
import json
import hashlib

from dotenv import load_dotenv
load_dotenv() 

from flask import Flask, render_template, request, redirect, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///skilltrack.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

INTERNSHIP_STATUSES = ["Applied", "Interviewing", "Offer", "Rejected"]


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


_anthropic_client = None
if os.environ.get("ANTHROPIC_API_KEY"):
    try:
        import anthropic
        _anthropic_client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    except ImportError:
        _anthropic_client = None


def get_ai_insights(target_role, skills, projects, internships):
    skill_names = [s.name for s in skills]
    project_titles = [p.title for p in projects]
    internship_companies = [i.company for i in internships]

    if _anthropic_client:
        try:
            prompt = (
                f"Target role: {target_role or 'not specified'}\n"
                f"Skills: {skill_names}\nProjects: {project_titles}\n"
                f"Internships: {internship_companies}\n\n"
                "Respond with strict JSON only: "
                '{"strengths": ["..."], "gaps": ["..."], "next_steps": ["..."]} '
                "with 2-3 short items in each list, grounded in the data above."
            )
            resp = _anthropic_client.messages.create(
                model="claude-sonnet-5",
                max_tokens=400,
                messages=[{"role": "user", "content": prompt}],
            )
            text = "".join(b.text for b in resp.content if b.type == "text").strip()
            if text.startswith("```"):
                text = text.strip("`").replace("json", "", 1).strip()
            data = json.loads(text)
            data["source"] = "ai"
            return data
        except Exception:
            pass  

    strengths, gaps = [], []
    if skill_names:
        strengths.append(f"{len(skill_names)} skill(s) logged, e.g. {', '.join(skill_names[:3])}")
    else:
        gaps.append("No skills logged yet — add the ones you actually use")

    if project_titles:
        strengths.append(f"{len(project_titles)} project(s) showing applied experience")
    else:
        gaps.append("No projects logged — even one strengthens your story")

    if internship_companies:
        strengths.append(f"{len(internship_companies)} internship application(s) tracked")
    else:
        gaps.append("No internships logged yet")

    if len(skill_names) < 5:
        gaps.append("Skill list is thin — aim for 5-8 specific, relevant skills")

    return {
        "strengths": strengths or ["You've started tracking — that's the hardest part"],
        "gaps": gaps,
        "next_steps": [
            "Add one project that proves a skill relevant to your target role",
            "Log a career note weekly to keep visible momentum",
            "Move any 'Applied' internship forward or follow up",
        ],
        "source": "heuristic",
    }


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        action = request.form["action"]
        username = request.form["username"].strip()
        password = hash_password(request.form["password"])

        if action == "register":
            existing = User.query.filter_by(username=username).first()
            if existing:
                flash("Username already exists", "error")
                return redirect("/")

            user = User(username=username, password=password)
            db.session.add(user)
            db.session.commit()
            flash("Registered successfully! You can log in now.", "success")
            return redirect("/")

        elif action == "login":
            user = User.query.filter_by(username=username, password=password).first()
            if user:
                session["user_id"] = user.id
                session["username"] = user.username
                flash("Welcome back!", "success")
                return redirect("/dashboard")

            flash("Invalid username or password", "error")
            return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out", "success")
    return redirect("/")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]

    if request.method == "POST":
        action = request.form["action"]

        if action == "skill":
            db.session.add(Skill(name=request.form["skill"], user_id=user_id))

        elif action == "project":
            db.session.add(Project(
                title=request.form["project"],
                status=request.form["project_status"],
                user_id=user_id,
            ))

        elif action == "internship":
            db.session.add(Internship(
                company=request.form["company"],
                status=request.form["intern_status"],
                user_id=user_id,
            ))

        elif action == "note":
            db.session.add(Note(text=request.form["note"], user_id=user_id))

        db.session.commit()
        flash("Added successfully!", "success")
        return redirect("/dashboard")

    skills = Skill.query.filter_by(user_id=user_id).all()
    projects = Project.query.filter_by(user_id=user_id).all()
    internships = Internship.query.filter_by(user_id=user_id).all()
    notes = Note.query.filter_by(user_id=user_id).all()

    score = (
        len(skills) * 10 +
        len(projects) * 15 +
        len(internships) * 20 +
        len(notes) * 5
    )

    pipeline = {status: [] for status in INTERNSHIP_STATUSES}
    pipeline["Other"] = []
    for i in internships:
        pipeline.get(i.status, pipeline["Other"]).append(i)

    return render_template(
        "dashboard.html",
        username=session.get("username", "User"),
        skills=skills,
        projects=projects,
        internships=internships,
        notes=notes,
        score=score,
        pipeline=pipeline,
        internship_statuses=INTERNSHIP_STATUSES,
        chart_data={
            "skills": len(skills),
            "projects": len(projects),
            "internships": len(internships),
            "notes": len(notes),
        },
    )


@app.route("/delete/<type>/<int:id>")
def delete(type, id):
    if "user_id" not in session:
        return redirect("/")

    model_map = {
        "skill": Skill,
        "project": Project,
        "internship": Internship,
        "note": Note,
    }

    model = model_map.get(type)
    if model:
        item = db.session.get(model, id)
        if item and item.user_id == session["user_id"]:
            db.session.delete(item)
            db.session.commit()

    flash("Deleted", "error")
    return redirect("/dashboard")


@app.route("/ai/insights", methods=["POST"])
def ai_insights():
    if "user_id" not in session:
        return jsonify({"error": "not authenticated"}), 401

    user_id = session["user_id"]
    target_role = request.json.get("target_role", "") if request.is_json else ""

    skills = Skill.query.filter_by(user_id=user_id).all()
    projects = Project.query.filter_by(user_id=user_id).all()
    internships = Internship.query.filter_by(user_id=user_id).all()

    return jsonify(get_ai_insights(target_role, skills, projects, internships))


if __name__ == "__main__":
    app.run(debug=True)