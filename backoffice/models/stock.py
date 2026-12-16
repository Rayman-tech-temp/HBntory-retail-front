from database import db


class Stock(db.Model):
    __tablename__ = "stock"

    __table_args__ = (
        db.CheckConstraint(
            "stock >= 0",
            name="check_stock_non_negative"
        ),
    )

    product_id = db.Column(
        db.Integer,
        primary_key=True
    )

    branch_id = db.Column(
        db.Integer,
        db.ForeignKey("branches.branch_id"),
        primary_key=True,
        nullable=False
    )

    stock = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    last_updated = db.Column(
        db.DateTime,
        nullable=False
    )