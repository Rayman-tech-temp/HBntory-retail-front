from functools import wraps

from flask import session, redirect, url_for, g, abort

from database import db
from models.user import User
from models.employee import employees_table


"""identifies the authenticated user and checks if the user is active. If not, it redirects to the login page."""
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

"""Verifies that the user has the specified role. If the user does not have the required role, it returns a 403 Forbidden error."""
def role_required(required_role):
    def decorator(view):
        @wraps(view)
        def wrapped_view(*args, **kwargs):
            employee = db.session.execute(
                employees_table.select().where(
                    employees_table.c.user_id == g.user.user_id
                )
            ).mappings().first()

            if employee is None or employee["role"] != required_role:
                abort(403)

            """Makes the authenticated employee record available to the route"""
            g.employee = employee

            return view(*args, **kwargs)

        return wrapped_view

    return decorator