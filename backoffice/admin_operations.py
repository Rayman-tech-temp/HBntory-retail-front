
from flask import Blueprint, render_template, request, redirect, url_for

from sqlalchemy.exc import IntegrityError

from auth import login_required, role_required
from database import db
from models.user import User
from models.employee import employees_table
from models.branch import Branch
from security import hash_password


# Create a Blueprint to group Admin User Management operations.
admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


@admin_bp.route("/users/add", methods=["GET", "POST"])
@login_required
@role_required("Admin")
def add_user():
    branches = Branch.query.all()
    error = None

    if request.method == "POST":
        username = request.form.get("name", "").strip()
        password = request.form.get("password")
        branch_id = request.form.get("branch_id")
        branch = db.session.get(Branch, branch_id)

        # Check required fields.
        if not username or not password or not branch_id:
            error = "Please complete all fields."

        # Check for an existing username.
        elif User.query.filter_by(name=username).first():
            error = "Username already exists."

        # Check that the selected branch exists.
        elif branch is None:
            error = "Please select a valid branch."

        else:
            try:
                user = User(
                    name=username,
                    password=hash_password(password),
                    active=True
                )

                db.session.add(user)
                db.session.flush()

                db.session.execute(
                    employees_table.insert().values(
                        user_id=user.user_id,
                        branch_id=branch.branch_id,
                        role="common user"
                    )
                )

                db.session.commit()

                return redirect(url_for("admin_dashboard"))

            except IntegrityError:
                db.session.rollback()
                error = "Unable to create user. Please check the information."

    return render_template(
        "add_user.html",
        branches=branches,
        error=error
    )


@admin_bp.route("/users/edit/<int:user_id>", methods=["GET", "POST"])
@login_required
@role_required("Admin")
def edit_user(user_id):
    user = db.session.get(User, user_id)

    if user is None:
        return redirect(url_for("admin_dashboard"))

    employee = db.session.execute(
        employees_table.select().where(
            employees_table.c.user_id == user.user_id
        )
    ).mappings().first()

    branches = Branch.query.all()
    error = None

    if request.method == "POST":
        active = request.form.get("active")
        password = request.form.get("password", "")

        # Check that the user has an employee record.
        if employee is None:
            error = "Employee record not found."

        # Check that a valid account status was selected.
        elif active not in ("0", "1"):
            error = "Please select a valid account status."

        # Validate branch assignment for Common Users.
        elif employee["role"] == "common user":
            branch_id = request.form.get("branch_id")
            branch = db.session.get(Branch, branch_id)

            if branch is None:
                error = "Please select a valid branch."

            else:
                db.session.execute(
                    employees_table.update().where(
                        employees_table.c.user_id == user.user_id
                    ).values(
                        branch_id=branch.branch_id
                    )
                )

        if error is None:
            user.active = (active == "1")

            # Update the password only if a new one was entered.
            if password:
                user.password = hash_password(password)

            db.session.commit()

            return redirect(url_for("admin_dashboard"))

    return render_template(
        "edit_user.html",
        user=user,
        employee=employee,
        branches=branches,
        error=error
    )