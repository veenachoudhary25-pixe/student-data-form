
from flask import Flask, render_template, request
from sheet_data import send_to_sheet
import json
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():

    user_name = request.form.get("user_name", "").strip()
    age = int(request.form["age"])
    cohort = int(request.form["cohort"])
    phase = int(request.form["phase"])
    help_needed = request.form.get("help", "").strip()

    record = {
        "User Name": user_name,
        "Age": age,
        "Cohort": cohort,
        "Phase": phase,
        "Help is needed.": help_needed
    }

    filename = os.path.join(app.root_path, "student_data.json")

    try:
        with open(filename, "r") as file:
            data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        data = []

    data.append(record)

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    try:
        send_to_sheet(record)
        return "Data saved successfully to Google Sheets!"

    except Exception as e:
        app.logger.exception("Google Sheets error")
        return "Data saved locally, but Google Sheets failed. Check server logs.", 500


if __name__ == "__main__":
    app.run(debug=True)
