from flask import Flask, render_template, redirect, url_for, request, flash, session

app = Flask(__name__)
app.secret_key = "afritech_secret_key_change_this_later"


# =========================
# 🏠 HOME
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# 🔐 AUTH PAGES
# =========================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email == "admin@afritech.com" and password == "1234":
            session["user"] = email
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials", "danger")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        flash("Account created successfully (demo mode)", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


# =========================
# 📊 DASHBOARD
# =========================
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        flash("Please login first", "warning")
        return redirect(url_for("login"))

    return render_template("dashboard.html", user=session["user"])


@app.route("/profile")
def profile():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("profile.html", user=session["user"])


# =========================
# 🎓 ACADEMY CONTENT PAGES
# =========================

@app.route("/courses")
def courses():
    return render_template("courses.html")


@app.route("/course/<course_id>")
def course_detail(course_id):
    return render_template("course_detail.html", course_id=course_id)


@app.route("/programs")
def programs():
    return render_template("programs.html")


# =========================
# ℹ️ INFO PAGES
# =========================

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# =========================
# 🚪 LOGOUT
# =========================
@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out", "info")
    return redirect(url_for("login"))


# =========================
# 🚀 RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)