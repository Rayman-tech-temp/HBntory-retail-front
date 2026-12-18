
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TIMESTAMP

from database import db


stock_table = db.Table(
    "stock",
    db.metadata,

    db.Column(
        "product_id",
        INTEGER(unsigned=True)
    ),

    db.Column(
        "stock",
        SMALLINT(unsigned=True),
        nullable=False
    ),

    db.Column(
        "branch_id",
        INTEGER(unsigned=True),
        db.ForeignKey("branches.branch_id")
    ),

    db.Column(
        "last_updated",
        TIMESTAMP
    )
)