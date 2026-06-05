from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("public/index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role", "ciudadano")

        if role == "bibliotecario":
            return redirect(url_for("admin"))

        return redirect(url_for("mi_perfil"))

    return render_template("auth/login.html")


@app.route("/registro")
def registro():
    return render_template("auth/registro.html")


@app.route("/mi-perfil")
def mi_perfil():
    return render_template("public/mi_perfil.html")


@app.route("/bibliotecas")
def bibliotecas():
    return render_template("public/bibliotecas.html")


@app.route("/admin")
def admin():
    return render_template("admin/admin.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404
