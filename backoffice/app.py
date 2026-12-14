import os
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    g,
    abort,
    send_from_directory
)

from config import Config
from database import db
from models.user import User
from models.employee import Employee
from models.branch import Branch
from security import verify_password


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

CLIENT_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "client_web"
)


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        user_id = session.get("user_id")

        if user_id is None:
            return redirect(url_for("login"))

        user = db.session.get(User, user_id)

        if user is None or not user.active:
            session.clear()
            return redirect(url_for("login"))

        g.user = user

        return view(*args, **kwargs)

    return wrapped_view


def role_required(required_role):
    def decorator(view):
        @wraps(view)
        def wrapped_view(*args, **kwargs):
            employee = Employee.query.filter_by(
                user_id=g.user.user_id
            ).first()

            if employee is None or employee.role != required_role:
                abort(403)

            g.employee = employee

            return view(*args, **kwargs)

        return wrapped_view

    return decorator


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("name")
        password = request.form.get("password")

        user = User.query.filter_by(name=username).first()

        if user is None or not user.active:
            return render_template(
                "login.html",
                error="Invalid username or password."
            )

        if not verify_password(user.password_hash, password):
            return render_template(
                "login.html",
                error="Invalid username or password."
            )

        employee = Employee.query.filter_by(
            user_id=user.user_id
        ).first()

        if employee is None:
            return render_template(
                "login.html",
                error="Invalid username or password."
            )

        session.clear()
        session["user_id"] = user.user_id

        if employee.role == "admin":
            return redirect(url_for("admin_dashboard"))

        elif employee.role == "common":
            return redirect(url_for("common_dashboard"))

        session.clear()

        return render_template(
            "login.html",
            error="Invalid username or password."
        )

    return render_template("login.html")


@app.route("/")
def home():
    return send_from_directory(CLIENT_FOLDER, "index.html")


@app.route("/client")
def client():
    return send_from_directory(CLIENT_FOLDER, "index.html")


@app.route("/client-assets/<path:filename>")
def client_assets(filename):
    return send_from_directory(CLIENT_FOLDER, filename)


@app.route("/admin/user/dashboard")
@login_required
@role_required("admin")
def admin_dashboard():
    return render_template("admin_user.html")


@app.route("/common/users/dashboard")
@login_required
@role_required("common")
def common_dashboard():
    return render_template("common_user.html")



if __name__ == "__main__":
    app.run(debug=True)