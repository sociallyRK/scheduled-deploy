from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

def load_file(filename):
    try:
        with open(filename, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return [f"⚠️ File not found: {filename}"]

@app.route("/")
def index():
    ist = datetime.now().astimezone().strftime("%A, %B %d, %Y — %I:%M %p IST")
    schedule = load_file("daily_schedule.txt")
    milestones = load_file("milestones.txt")
    goals = load_file("development_goals.txt")
    return render_template("index.html", date=ist, schedule=schedule, milestones=milestones, goals=goals)

if __name__ == "__main__":
    app.run(debug=True)
