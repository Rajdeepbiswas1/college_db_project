from config import db

class NonTeachingStaffModel(db.Model):
    __tablename__ = "nonteachingstaff"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    staff_id = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    role = db.Column(db.String(100), nullable=True)
    contact_number = db.Column(db.String(20), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    responsibilities = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return f"<NonTeachingStaff {self.name}>"
