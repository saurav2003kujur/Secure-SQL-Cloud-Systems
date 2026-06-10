from flask import Flask, render_template, request
from database import create_tables
from auth import register_user, verify_user
from sql_detector import is_suspicious
from attack_logger import log_attack
from dashboard_manager import get_dashboard_stats

app = Flask(__name__)

create_tables()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        capability = register_user(username, password)

        return render_template(
    "register_success.html",
    capability=capability
)
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        capability = request.form["capability"]

        if (
            is_suspicious(username)
            or
            is_suspicious(password)
        ):
            log_attack(f"{username} | {password}")

            return """
            <h2>SQL Injection Attack Detected!</h2>
            """

        if verify_user(username, password, capability):

          stats = get_dashboard_stats()

          return render_template(
            "dashboard.html",
            total_users=stats["total_users"],
            total_attacks=stats["total_attacks"]
    )

          return """
        <h2>Invalid Credentials</h2>
        <a href='/login'>Try Again</a>
        """

    return render_template("login.html")

@app.route("/security-logs")
def security_logs():

    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM attack_logs
        ORDER BY id DESC
        """
    )

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        "security_logs.html",
        logs=logs
    )


if __name__ == "__main__":
    app.run(debug=True)