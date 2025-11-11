from config import db

class StudentModel(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_no = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    address = db.Column(db.String(255), nullable=True)            # Add this line
    placement_record = db.Column(db.String(255), nullable=True)    # Add this line
    marks = db.Column(db.String(255), nullable=True)               # Add this line

    def __repr__(self):
        return f"<Student {self.name}>"
