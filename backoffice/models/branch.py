from sqlalchemy.dialects.mysql import INTEGER

from database import db


class Branch(db.Model):
    __tablename__ = "branches"

    branch_id = db.Column(
        INTEGER(unsigned=True),
        primary_key=True
    )

    address = db.Column(
        db.String(124),
        nullable=False
    )

    post_code = db.Column(
        db.SmallInteger
    )