from flask import Flask, request, session, redirect, render_template_string

app = Flask(__name__)
app.secret_key = "development-secret-key"

@app.route("/")
def home():
    return """
    <h1>Welcome to endsemlab5</h1>
    <a href='/login'>Login</a>
    """

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "admin123":
            session["username"] = username
            return redirect("/dashboard")

        return "Invalid username or password"

    return render_template_string("""
        <h2>Login Page</h2>
        <form method="POST">
            <input name="username" placeholder="Username" required>
            <input name="password" type="password"
                   placeholder="Password" required>
            <button type="submit">Login</button>
        </form>
    """)

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect("/login")
    return "<h1>Welcome to Dashboard</h1>"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)