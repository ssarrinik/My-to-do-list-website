from flask import Flask, render_template, url_for, request
from flask_bootstrap import Bootstrap5
from select import select
from werkzeug.utils import redirect
from taskForms import TaskForm, UpdateTaskForm
from Models import db, Task
from sqlalchemy import select
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "a_default_secret_key_for_testing")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
db.init_app(app)
bootstrap = Bootstrap5(app)

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def home():
    form = TaskForm()
    if form.validate_on_submit():
        task = Task(
            title=form.title.data,
            description=form.description.data,
            due_date=form.due_date.data,
            completed=form.completed.data,
            priority=form.priority.data,
            time=form.time.data
        )
        db.session.add(task)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("home.html", form=form)


@app.route("/tasks", methods=["GET"])
def tasks():
    page = request.args.get('page', 1, type=int)
    stmt = select(Task).order_by(Task.due_date)
    pagination = db.paginate(stmt, page=page, per_page=6)
    return render_template("ViewTasks.html", pagination=pagination)

@app.route("/tasks/<int:id>", methods=["GET", "POST"])
def view_task(id):
    task = db.get_or_404(Task, id)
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



@app.route("/login", methods=["GET","POST"])
def login():
    return render_template("Login/loginform.html")


if __name__ == "__main__":
    app.run(debug=True)
