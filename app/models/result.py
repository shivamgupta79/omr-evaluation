from app import db

class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(64), nullable=True)
    subject1 = db.Column(db.Integer, nullable=False)
    subject2 = db.Column(db.Integer, nullable=False)
    subject3 = db.Column(db.Integer, nullable=False)
    subject4 = db.Column(db.Integer, nullable=False)
    subject5 = db.Column(db.Integer, nullable=False)
    total = db.Column(db.Integer, nullable=False)
    filename = db.Column(db.String(128), nullable=False)
