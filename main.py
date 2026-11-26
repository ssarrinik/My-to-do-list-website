from flask import Flask, render_template, url_for, request, flash, abort
from flask_bootstrap import Bootstrap5
from select import select
from werkzeug.utils import redirect
from urllib.parse import urlparse
from taskForms import TaskForm, UpdateTaskForm, LoginForm, RegisterForm
from Models import db, Task, User
from sqlalchemy import select
from flask_login import LoginManager, login_user, login_required, current_user, logout_user
from werkzeug.security import check_password_hash, generate_password_hash
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
login_manager = LoginManager()

db.init_app(app)
bootstrap = Bootstrap5(app)
login_manager.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/users", methods=["GET", "POST"])
@login_required
def home():
    form = TaskForm()

    if form.validate_on_submit():
        task = Task(
            title=form.title.data,
            description=form.description.data,
            due_date=form.due_date.data,
            completed=form.completed.data,
            priority=form.priority.data,
            time=form.time.data,
            user_id=current_user.id
        )
        db.session.add(task)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("home.html", form=form)


@app.route("/tasks", methods=["GET"])
@login_required
def tasks():
    page = request.args.get('page', 1, type=int)
    stmt = select(Task).where(Task.user_id == current_user.id).order_by(Task.due_date)
    pagination = db.paginate(stmt, page=page, per_page=6)
    return render_template("ViewTasks.html", pagination=pagination)

@app.route("/tasks/<int:id>", methods=["GET", "POST"])
@login_required
def view_task(id):
    stmt = select(Task).where(Task.id == id, Task.user_id == current_user.id)
    task = db.first_or_404(stmt)

    form = UpdateTaskForm(title=task.title,
                    due_date=task.due_date,
                    description=task.description,
                    completed=task.completed,
                    priority=task.priority,
                    time=task.time)
    form.submit.label.text = "Update Task"

    if request.method == "POST":
        if form.submit.data:
            task.title = form.title.data
            task.due_date = form.due_date.data
            task.description = form.description.data
            task.completed = form.completed.data
            task.priority = form.priority.data
            task.time = form.time.data
            db.session.commit()
        elif form.delete.data:
            db.session.delete(task)
            db.session.commit()

        return redirect(url_for("tasks"))

    return render_template("task_preview.html", task=task, form=form)

@login_manager.user_loader
def load_user(user_id):
    return db.get_or_404(User, user_id)

def url_has_allowed_host_and_scheme(url, allowed_host):
    parsed = urlparse(url)
    return parsed.netloc == "" or parsed.netloc == allowed_host

@app.route("/", methods=["GET","POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        user = db.session.execute(select(User).where(User.email == email)).scalar()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('Logged in successfully.')
            next = request.args.get('next')
            if next and not url_has_allowed_host_and_scheme(next, request.host):
                return abort(400)

            if next:
                return redirect(next)
            else:
                return redirect(url_for("home"))
        else:
            flash("Invalid email or password.")


    return render_template("Login/loginform.html", form=form)

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data,
                    email=form.email.data,
                    password=generate_password_hash(password=form.password.data))
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("login"))
    return render_template("Login/register.html", form=form)


@app.route('/toggle_task/<int:id>', methods=['POST'])
@login_required
def toggle_task(id):
    task = Task.query.get_or_404(id)
    task.completed = 0 if task.completed == 1 else 1
    db.session.commit()
    page = request.args.get('page', 1, type=int)
    return redirect(request.referrer or url_for('tasks', page=page))

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
