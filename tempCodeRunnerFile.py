from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "kunci-rahasia-praktikum-flask"


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nama = request.form.get("nama", "").strip()
        nim = request.form.get("nim", "").strip()

        if nama and nim:
            session["nama"] = nama
            session["nim"] = nim
            return redirect(url_for("index"))

        return render_template("login.html", error="Nama dan NIM wajib diisi.")

    return render_template("login.html")


@app.route("/")
def index():
    if "nama" not in session or "nim" not in session:
        return redirect(url_for("login"))

    return render_template("index.html", nama=session["nama"], nim=session["nim"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)