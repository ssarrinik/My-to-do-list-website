from flask import Flask, render_template, url_for
from flask_bootstrap import Bootstrap5
from werkzeug.utils import redirect
from taskForms import TaskForm
from Models import db, Task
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
            priority=form.priority.data
        )
        db.session.add(task)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("home.html", form=form)


@app.route("/view_tasks", methods=["GET"])
def view_tasks():
    return render_template("ViewTasks.html")


if __name__ == "__main__":
    app.run(debug=True)
