from flask import Flask, render_template, request

app = Flask(__name__)
# KU-style grade system
def marks_to_grade_point(marks):
    if marks >= 90:
        return "A+", 4.0
    elif marks >= 85:
        return "A", 4.0
    elif marks >= 80:
        return "A-", 3.8
    elif marks >= 75:
        return "B+", 3.4
    elif marks >= 71:
        return "B", 3.0
    elif marks >= 68:
        return "B-", 2.8
    elif marks >= 64:
        return "C+", 2.4
    elif marks >= 61:
        return "C", 2.0
    elif marks >= 57:
        return "C-", 1.8
    elif marks >= 53:
        return "D+", 1.4
    elif marks >= 45:
        return "D", 1.0
    else:
        return "F", 0.0

@app.route("/", methods=["GET", "POST"])
def index():
    cgpa = None
    percentage = None
    remarks = None
    results = []

    total_marks = 0
    total_grade_points = 0
    total_credits = 0

    if request.method == "POST":

        courses = request.form.get("courses")
        courses = int(courses) if courses and courses.isdigit() else 0

        marks_list = request.form.getlist("marks")
        credits_list = request.form.getlist("credits")

        if courses > 0:

            for i in range(len(marks_list)):

                if marks_list[i].strip() == "" or credits_list[i].strip() == "":
                    continue

                marks = float(marks_list[i])
                credit = float(credits_list[i])
                grade, gp = marks_to_grade_point(marks)

                total_marks += marks
                total_credits += credit
                total_grade_points += (gp * credit)

                results.append({
                    "subject": f"Subject {i+1}",
                    "marks": marks,
                    "credit": credit,
                    "grade": grade,
                    "gp": gp
                })

            if total_credits > 0:
                cgpa = round(total_grade_points / total_credits, 2)
                percentage = round(total_marks / courses, 2)

            if cgpa is not None:
                remarks = "Good" if cgpa >= 2.5 else "Poor"

    return render_template("index.html",
                           cgpa=cgpa,
                           percentage=percentage,
                           remarks=remarks,
                           results=results,
                           total_marks=round(total_marks, 1),
                           total_credits=round(total_credits, 1),
                           total_grade_points=round(total_grade_points, 1))
if __name__ == "__main__":
    app.run(debug=True)