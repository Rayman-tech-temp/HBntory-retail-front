from sqlalchemy.dialects.mysql import CHAR, INTEGER

from database import db


class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(
        INTEGER(unsigned=True),
        primary_key=True
    )

    name = db.Column(
        db.String(62),
        nullable=False
    )

    password = db.Column(
        db.String(124),
        nullable=False
    )

    phone = db.Column(
        "phone_mob",
        CHAR(10)
    )

    active = db.Column(
        db.Boolean,
        nullable=False
    )