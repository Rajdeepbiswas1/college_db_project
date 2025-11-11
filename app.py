from flask import Flask, render_template, request, redirect, url_for, flash
from config import app, db
from models.student_model import StudentModel
from models.course_model import CourseModel
from models.faculty_model import FacultyModel
from models.nonteachingstaff_model import NonTeachingStaffModel

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# ---------------- NON-TEACHING STAFF ----------------

@app.route('/add-nonteachingstaff', methods=['GET', 'POST'])
def add_nonteachingstaff():
    if request.method == 'POST':
        name = request.form['name']
        staff_id = request.form['staff_id']
        email = request.form['email']
        role = request.form.get('role')
        contact_number = request.form.get('contact_number')
        address = request.form.get('address')
        responsibilities = request.form.get('responsibilities')

        if not name or not staff_id or not email:
            flash("Name, Staff ID, and Email are required!", "error")
        else:
            try:
                nts = NonTeachingStaffModel(
                    name=name,
                    staff_id=staff_id,
                    email=email,
                    role=role,
                    contact_number=contact_number,
                    address=address,
                    responsibilities=responsibilities
                )
                db.session.add(nts)
                db.session.commit()
                flash("Non-teaching staff added successfully!", "success")
            except:
                db.session.rollback()
                flash("Error: Staff ID or Email may already exist.", "error")
        return redirect(url_for('add_nonteachingstaff'))
    return render_template('add_nonteachingstaff.html')


@app.route('/view-nonteachingstaff')
def view_nonteachingstaff():
    nts_list = NonTeachingStaffModel.query.all()
    return render_template('view_nonteachingstaff.html', nonteachingstaff=nts_list)


@app.route('/edit-nonteachingstaff/<int:id>', methods=['GET', 'POST'])
def edit_nonteachingstaff(id):
    nts = NonTeachingStaffModel.query.get_or_404(id)
    if request.method == 'POST':
        nts.name = request.form['name']
        nts.staff_id = request.form['staff_id']
        nts.email = request.form['email']
        nts.role = request.form.get('role')
        nts.contact_number = request.form.get('contact_number')
        nts.address = request.form.get('address')
        nts.responsibilities = request.form.get('responsibilities')
        try:
            db.session.commit()
            flash("Non-teaching staff updated successfully!", "success")
        except:
            db.session.rollback()
            flash("Error updating non-teaching staff. Staff ID or Email may exist.", "error")
        return redirect(url_for('view_nonteachingstaff'))
    return render_template('edit_nonteachingstaff.html', nonteachingstaff=nts)


@app.route('/delete-nonteachingstaff/<int:id>')
def delete_nonteachingstaff(id):
    nts = NonTeachingStaffModel.query.get_or_404(id)
    try:
        db.session.delete(nts)
        db.session.commit()
        flash("Non-teaching staff deleted successfully!", "success")
    except:
        db.session.rollback()
        flash("Error deleting non-teaching staff.", "error")
    return redirect(url_for('view_nonteachingstaff'))


# ---------------- FACULTY ----------------
@app.route('/add-faculty', methods=['GET', 'POST'])
def add_faculty():
    if request.method == 'POST':
        name = request.form['name']
        employee_id = request.form['employee_id']
        email = request.form['email']
        department = request.form.get('department')
        phone = request.form.get('phone')

        if not name or not employee_id or not email:
            flash("Name, Employee ID, and Email are required!", "error")
        else:
            try:
                faculty = FacultyModel(
                    name=name,
                    employee_id=employee_id,
                    email=email,
                    department=department,
                    phone=phone
                )
                db.session.add(faculty)
                db.session.commit()
                flash("Faculty added successfully!", "success")
            except:
                db.session.rollback()
                flash("Error: Employee ID or Email may already exist.", "error")
        return redirect(url_for('add_faculty'))
    return render_template('add_faculty.html')
# View Faculty
@app.route('/view-faculty')
def view_faculty():
    faculty_list = FacultyModel.query.all()
    return render_template('view_faculty.html', faculty=faculty_list)

@app.route('/edit-faculty/<int:id>', methods=['GET', 'POST'])
def edit_faculty(id):
    faculty = FacultyModel.query.get_or_404(id)
    if request.method == 'POST':
        faculty.name = request.form['name']
        faculty.employee_id = request.form['employee_id']
        faculty.email = request.form['email']
        faculty.department = request.form.get('department')
        faculty.phone = request.form.get('phone')
        try:
            db.session.commit()
            flash("Faculty updated successfully!", "success")
        except:
            db.session.rollback()
            flash("Error updating faculty. Employee ID or Email may exist.", "error")
        return redirect(url_for('view_faculty'))
    return render_template('edit_faculty.html', faculty=faculty)

@app.route('/delete-faculty/<int:id>')
def delete_faculty(id):
    faculty = FacultyModel.query.get_or_404(id)
    try:
        db.session.delete(faculty)
        db.session.commit()
        flash("Faculty deleted successfully!", "success")
    except:
        db.session.rollback()
        flash("Error deleting faculty.", "error")
    return redirect(url_for('view_faculty'))


# ---------------- STUDENTS ----------------
@app.route('/add-student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        roll_no = request.form['roll_no']
        email = request.form['email']
        address = request.form.get('address')
        placement_record = request.form.get('placement_record')
        marks = request.form.get('marks')

        if not name or not roll_no or not email:
            flash("Name, Roll No, and Email are required!", "error")
        else:
            try:
                student = StudentModel(
                    name=name,
                    roll_no=roll_no,
                    email=email,
                    address=address,
                    placement_record=placement_record,
                    marks=marks
                )
                db.session.add(student)
                db.session.commit()
                flash("Student added successfully!", "success")
            except:
                db.session.rollback()
                flash("Error: Roll No or Email already exists.", "error")
        return redirect(url_for('add_student'))
    return render_template('add_student.html')
@app.route('/view-students')
def view_students():
    students = StudentModel.query.all()
    return render_template('view_students.html', students=students)

@app.route('/edit-student/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = StudentModel.query.get_or_404(id)
    if request.method == 'POST':
        student.name = request.form['name']
        student.roll_no = request.form['roll_no']
        student.email = request.form['email']
        student.address = request.form.get('address')
        student.placement_record = request.form.get('placement_record')
        student.marks = request.form.get('marks')
        try:
            db.session.commit()
            flash("Student updated successfully!", "success")
        except:
            db.session.rollback()
            flash("Error updating student. Roll No or Email may exist.", "error")
        return redirect(url_for('view_students'))
    return render_template('edit_student.html', student=student)
@app.route('/delete-student/<int:id>')
def delete_student(id):
    student = StudentModel.query.get_or_404(id)
    try:
        db.session.delete(student)
        db.session.commit()
        flash("Student deleted successfully!", "success")
    except:
        db.session.rollback()
        flash("Error deleting student.", "error")
    return redirect(url_for('view_students'))

# ---------------- COURSES ----------------
@app.route('/add-course', methods=['GET', 'POST'])
def add_course():
    if request.method == 'POST':
        course_name = request.form['course_name']
        course_code = request.form['course_code']
        if not course_name or not course_code:
            flash("All fields are required!", "error")
        else:
            try:
                course = CourseModel(course_name=course_name, course_code=course_code)
                db.session.add(course)
                db.session.commit()
                flash("Course added successfully!", "success")
            except:
                db.session.rollback()
                flash("Error: Course code already exists.", "error")
        return redirect(url_for('add_course'))
    return render_template('add_course.html')

@app.route('/view-courses')
def view_courses():
    courses = CourseModel.query.all()
    return render_template('view_courses.html', courses=courses)

@app.route('/edit-course/<int:id>', methods=['GET', 'POST'])
def edit_course(id):
    course = CourseModel.query.get_or_404(id)
    if request.method == 'POST':
        course.course_name = request.form['course_name']
        course.course_code = request.form['course_code']
        try:
            db.session.commit()
            flash("Course updated successfully!", "success")
        except:
            db.session.rollback()
            flash("Error updating course. Code may exist.", "error")
        return redirect(url_for('view_courses'))
    return render_template('edit_course.html', course=course)

@app.route('/delete-course/<int:id>')
def delete_course(id):
    course = CourseModel.query.get_or_404(id)
    try:
        db.session.delete(course)
        db.session.commit()
        flash("Course deleted successfully!", "success")
    except:
        db.session.rollback()
        flash("Error deleting course.", "error")
    return redirect(url_for('view_courses'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # create tables if they don't exist
    app.run(debug=True)