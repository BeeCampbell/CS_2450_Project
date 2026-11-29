from flask import Flask, request, render_template, redirect

app = Flask(__name__)

# Sample times students can book
slots = [
    {"machine": "Washer 1", "time": "9:00 AM", "booked": False},
    {"machine": "Washer 1", "time": "10:00 AM", "booked": False},
    {"machine": "Washer 2", "time": "9:00 AM", "booked": False},
    {"machine": "Washer 2", "time": "10:00 AM", "booked": False},
]

message = ""


@app.route("/")
def home():
    return render_template("index.html", slots=slots, message=message)


@app.route("/book", methods=["POST"])
def book():
    global message

    student_name = request.form["student_name"]
    slot_number = int(request.form["slot_number"])

    if slots[slot_number]["booked"]:
        message = "Sorry, that time was just booked. Please choose another."
    else:
        slots[slot_number]["booked"] = True
        slots[slot_number]["student"] = student_name
        message = (
            "Your time is booked: "
            + slots[slot_number]["machine"]
            + " at "
            + slots[slot_number]["time"]
        )

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
