from sqlalchemy.dialects.mysql import INTEGER, TINYTEXT

from database import db


employees_table = db.Table(
    "employees",
    db.metadata,

    db.Column(
        "user_id",
        INTEGER(unsigned=True),
        db.ForeignKey("users.user_id")
    ),

    db.Column(
        "branch_id",
        INTEGER(unsigned=True),
        db.ForeignKey("branches.branch_id")
    ),

    db.Column(
        "role",
        TINYTEXT,
        nullable=False
    )
)