from datetime import datetime

import requests
from flask import (
    Blueprint,
    request,
    redirect,
    url_for,
    flash,
    g
)
from sqlalchemy.exc import SQLAlchemyError

from auth import login_required, role_required
from database import db
from models.stock import stock_table
from product_api import get_product


# Create a Blueprint to group the Common User stock operations.
common_bp = Blueprint(
    "common",
    __name__,
    url_prefix="/common"
)


@common_bp.route("/stock/add", methods=["POST"])
@login_required
@role_required("common user")
def add_stock():

    product_id = request.form.get("product_id")
    quantity = request.form.get("quantity")

    if not product_id or not quantity:
        flash("Product ID and quantity are required.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        product_id = int(product_id)
        quantity = int(quantity)

    except ValueError:
        flash("Product ID and quantity must be valid integers.", "error")
        return redirect(url_for("common_dashboard"))

    if product_id <= 0 or quantity <= 0:
        flash("Product ID and quantity must be greater than zero.", "error")
        return redirect(url_for("common_dashboard"))

    branch_id = g.employee["branch_id"]

    if branch_id is None:
        flash("Your account is not assigned to a branch.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        product = get_product(product_id)

    except requests.RequestException as error:
        print(f"Product API error: {error}")

        flash("Unable to verify the product. Please try again.", "error")
        return redirect(url_for("common_dashboard"))

    if product is None:
        flash("Product ID does not exist.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        stock_item = db.session.execute(
            stock_table.select().where(
                stock_table.c.product_id == product_id,
                stock_table.c.branch_id == branch_id
            )
        ).mappings().first()

        if stock_item:
            db.session.execute(
                stock_table.update().where(
                    stock_table.c.product_id == product_id,
                    stock_table.c.branch_id == branch_id
                ).values(
                    stock=stock_table.c.stock + quantity,
                    last_updated=datetime.now()
                )
            )

        else:
            db.session.execute(
                stock_table.insert().values(
                    product_id=product_id,
                    branch_id=branch_id,
                    stock=quantity,
                    last_updated=datetime.now()
                )
            )

        db.session.commit()

    except SQLAlchemyError as error:
        db.session.rollback()

        print(f"Database error while adding stock: {error}")

        flash("Unable to update stock. Please try again.", "error")
        return redirect(url_for("common_dashboard"))

    flash("Stock added successfully.", "success")

    return redirect(url_for("common_dashboard"))


@common_bp.route("/stock/remove", methods=["POST"])
@login_required
@role_required("common user")
def remove_stock():

    product_id = request.form.get("product_id")
    quantity = request.form.get("quantity")

    if not product_id or not quantity:
        flash("Product ID and quantity are required.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        product_id = int(product_id)
        quantity = int(quantity)

    except ValueError:
        flash("Product ID and quantity must be valid integers.", "error")
        return redirect(url_for("common_dashboard"))

    if product_id <= 0 or quantity <= 0:
        flash("Product ID and quantity must be greater than zero.", "error")
        return redirect(url_for("common_dashboard"))

    branch_id = g.employee["branch_id"]

    if branch_id is None:
        flash("Your account is not assigned to a branch.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        stock_item = db.session.execute(
            stock_table.select().where(
                stock_table.c.product_id == product_id,
                stock_table.c.branch_id == branch_id
            )
        ).mappings().first()

        if stock_item is None:
            flash("This product is not currently in your branch stock.", "error")
            return redirect(url_for("common_dashboard"))

        if quantity > stock_item["stock"]:
            flash("Insufficient stock available.", "error")
            return redirect(url_for("common_dashboard"))

        db.session.execute(
            stock_table.update().where(
                stock_table.c.product_id == product_id,
                stock_table.c.branch_id == branch_id
            ).values(
                stock=stock_table.c.stock - quantity,
                last_updated=datetime.now()
            )
        )

        db.session.commit()

    except SQLAlchemyError as error:
        db.session.rollback()

        print(f"Database error while removing stock: {error}")

        flash("Unable to update stock. Please try again.", "error")
        return redirect(url_for("common_dashboard"))

    flash("Stock removed successfully.", "success")

    return redirect(url_for("common_dashboard"))


@common_bp.route("/stock/check", methods=["POST"])
@login_required
@role_required("common user")
def check_stock():

    product_id = request.form.get("product_id")

    if not product_id:
        flash("Product ID is required.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        product_id = int(product_id)

    except ValueError:
        flash("Product ID must be a valid integer.", "error")
        return redirect(url_for("common_dashboard"))

    if product_id <= 0:
        flash("Product ID must be greater than zero.", "error")
        return redirect(url_for("common_dashboard"))

    branch_id = g.employee["branch_id"]

    if branch_id is None:
        flash("Your account is not assigned to a branch.", "error")
        return redirect(url_for("common_dashboard"))

    try:
        stock_item = db.session.execute(
            stock_table.select().where(
                stock_table.c.product_id == product_id,
                stock_table.c.branch_id == branch_id
            )
        ).mappings().first()

        if stock_item is None:
            flash("This product has no stock record at your branch.", "error")

        else:
            flash(
                f"Product ID {product_id} has {stock_item['stock']} units available.",
                "success"
            )

    except SQLAlchemyError as error:
        print(f"Database error while checking stock: {error}")

        flash("Unable to check stock. Please try again.", "error")

    return redirect(url_for("common_dashboard"))