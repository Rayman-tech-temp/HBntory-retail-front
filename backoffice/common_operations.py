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
from models.stock import Stock
from product_api import get_product


# Create a Blueprint to group the Common User stock operations.
common_bp = Blueprint(
    "common",
    __name__,
    url_prefix="/common"
)


@common_bp.route("/stock/add", methods=["POST"])
@login_required
@role_required("common")
def add_stock():

    # STEP 1: Read the product ID and quantity submitted through the form.
    product_id = request.form.get("product_id")
    quantity = request.form.get("quantity")

    # STEP 2: Make sure both required values have been provided.
    if not product_id or not quantity:
        flash("Product ID and quantity are required.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 3: Convert the submitted form values from strings into integers.
    # Form data is received as strings, so it must be converted before calculations.
    try:
        product_id = int(product_id)
        quantity = int(quantity)

    except ValueError:
        flash("Product ID and quantity must be valid integers.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 4: Ensure the product ID and quantity are positive numbers.
    if product_id <= 0 or quantity <= 0:
        flash("Product ID and quantity must be greater than zero.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 5: Get the branch ID belonging to the authenticated employee.
    # This ensures stock is added only to the employee's assigned branch.
    branch_id = g.employee.branch_id

    if branch_id is None:
        flash("Your account is not assigned to a branch.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 6: Verify that the product exists in the external Product API.
    # Do this before making any changes to the database.
    try:
        product = get_product(product_id)

    except requests.RequestException as error:
        # Handle API connection or HTTP errors without changing stock.
        print(f"Product API error: {error}")

        flash("Unable to verify the product. Please try again.", "error")
        return redirect(url_for("common_dashboard"))

    if product is None:
        flash("Product ID does not exist.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 7: Find the product's stock record for this specific branch.
    try:
        stock_item = Stock.query.filter_by(
            product_id=product_id,
            branch_id=branch_id
        ).first()

        # If a stock record already exists, increase its quantity.
        if stock_item:
            stock_item.stock += quantity

        # Otherwise, create a new stock record for this product and branch.
        else:
            stock_item = Stock(
                product_id=product_id,
                branch_id=branch_id,
                stock=quantity
            )
            db.session.add(stock_item)

        # Update the timestamp to record when the stock was last changed.
        stock_item.last_updated = datetime.now()

        # Commit the transaction to save the stock changes in MySQL.
        db.session.commit()

    except SQLAlchemyError as error:
        # Roll back the transaction if a database operation fails.
        db.session.rollback()

        print(f"Database error while adding stock: {error}")

        flash("Unable to update stock. Please try again.", "error")

        return redirect(url_for("common_dashboard"))

    flash("Stock added successfully.", "success")

    return redirect(url_for("common_dashboard"))


@common_bp.route("/stock/remove", methods=["POST"])
@login_required
@role_required("common")
def remove_stock():

    # STEP 1: Read the product ID and quantity submitted through the form.
    product_id = request.form.get("product_id")
    quantity = request.form.get("quantity")

    # STEP 2: Make sure both required values have been provided.
    if not product_id or not quantity:
        flash("Product ID and quantity are required.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 3: Convert the submitted values into integers.
    try:
        product_id = int(product_id)
        quantity = int(quantity)

    except ValueError:
        flash("Product ID and quantity must be valid integers.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 4: Ensure the product ID and quantity are positive numbers.
    if product_id <= 0 or quantity <= 0:
        flash("Product ID and quantity must be greater than zero.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 5: Get the branch ID belonging to the authenticated employee.
    # This prevents the employee from removing stock from another branch.
    branch_id = g.employee.branch_id

    if branch_id is None:
        flash("Your account is not assigned to a branch.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 6: Find the product's stock record at the employee's branch.
    try:
        stock_item = Stock.query.filter_by(
            product_id=product_id,
            branch_id=branch_id
        ).first()

        # Stop if the product does not have a stock record at this branch.
        if stock_item is None:
            flash("This product is not currently in your branch stock.", "error")
            return redirect(url_for("common_dashboard"))

        # Prevent the available stock quantity from becoming negative.
        if quantity > stock_item.stock:
            flash("Insufficient stock available.", "error")
            return redirect(url_for("common_dashboard"))

        # STEP 7: Subtract the requested quantity from the available stock.
        stock_item.stock -= quantity

        # Keep the stock record even if its quantity reaches zero.
        # Update the timestamp to record when the stock was changed.
        stock_item.last_updated = datetime.now()

        # Commit the transaction to save the updated quantity in MySQL.
        db.session.commit()

    except SQLAlchemyError as error:
        # Roll back the transaction if a database operation fails.
        db.session.rollback()

        print(f"Database error while removing stock: {error}")

        flash("Unable to update stock. Please try again.", "error")

        return redirect(url_for("common_dashboard"))

    flash("Stock removed successfully.", "success")

    return redirect(url_for("common_dashboard"))


@common_bp.route("/stock/check", methods=["POST"])
@login_required
@role_required("common")
def check_stock():

    # STEP 1: Read the product ID submitted through the form.
    product_id = request.form.get("product_id")

    # STEP 2: Make sure a product ID has been provided.
    if not product_id:
        flash("Product ID is required.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 3: Convert the submitted product ID into an integer.
    try:
        product_id = int(product_id)

    except ValueError:
        flash("Product ID must be a valid integer.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 4: Ensure the product ID is a positive number.
    if product_id <= 0:
        flash("Product ID must be greater than zero.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 5: Get the branch ID belonging to the authenticated employee.
    # Stock checks are restricted to the employee's assigned branch.
    branch_id = g.employee.branch_id

    if branch_id is None:
        flash("Your account is not assigned to a branch.", "error")
        return redirect(url_for("common_dashboard"))

    # STEP 6: Find the product's stock record at this specific branch.
    try:
        stock_item = Stock.query.filter_by(
            product_id=product_id,
            branch_id=branch_id
        ).first()

        # If no record exists, inform the user that the product
        # is not recorded in their branch's stock.
        if stock_item is None:
            flash("This product has no stock record at your branch.", "error")

        # If a record exists, display its current available quantity.
        # This also reports zero when the product has a retained zero-stock record.
        else:
            flash(
                f"Product ID {product_id} has {stock_item.stock} units available.",
                "success"
            )

    except SQLAlchemyError as error:
        # Handle database errors without exposing technical details to the user.
        print(f"Database error while checking stock: {error}")

        flash("Unable to check stock. Please try again.", "error")

    return redirect(url_for("common_dashboard"))