import os
import requests

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    send_from_directory,
    g
)

from config import Config
from database import db
from models.user import User
from models.employee import Employee
from models.branch import Branch
from models.stock import Stock
from security import verify_password
from common_operations import common_bp
from admin_operations import admin_bp
from auth import login_required, role_required
from product_api import get_product

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(common_bp)
app.register_blueprint(admin_bp)


CLIENT_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "client_web"
)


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


@app.route("/admin/users/dashboard")
@login_required
@role_required("admin")
def admin_dashboard():
    # Retrieve users and their employee and branch information.
    users = db.session.query(
        User,
        Employee,
        Branch
    ).outerjoin(
        Employee,
        User.user_id == Employee.user_id
    ).outerjoin(
        Branch,
        Employee.branch_id == Branch.branch_id
    ).all()

    # Count all registered users.
    total_users = User.query.count()

    # Count users whose accounts are active.
    active_users = User.query.filter_by(active=True).count()

    return render_template(
        "admin_user.html",
        users=users,
        total_users=total_users,
        active_users=active_users
    )


@app.route("/common/users/dashboard")
@login_required
@role_required("common")
def common_dashboard():
    # Get stock records belonging to the employee's assigned branch.
    stock_items = Stock.query.filter_by(
        branch_id=g.employee.branch_id
    ).all()

    # Count products that currently have available stock.
    products_in_stock = sum(
        1 for item in stock_items
        if item.stock > 0
    )

    # Calculate the total quantity of stock at this branch.
    total_stock_quantity = sum(
        item.stock for item in stock_items
    )

    # Get the employee's assigned branch.
    branch = db.session.get(Branch, g.employee.branch_id)

    # Retrieve product details from the external Product API.
    products = {}

    for item in stock_items:
        try:
            product = get_product(item.product_id)

            if product is not None:
                products[item.product_id] = product

        except requests.RequestException as error:
            print(f"Product API error: {error}")

    return render_template(
        "common_user.html",
        stock_items=stock_items,
        products=products,
        branch=branch,
        products_in_stock=products_in_stock,
        total_stock_quantity=total_stock_quantity
    )



if __name__ == "__main__":
    app.run(debug=True)