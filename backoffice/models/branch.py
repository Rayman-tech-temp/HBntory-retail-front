from database import db


class Branch(db.Model):
    __tablename__ = "branch"

    branch_id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(255), nullable=False)
    postcode = db.Column(db.String(10), nullable=False)
