from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

@app.route("/servicos")
def servicos():
    return render_template("servicos.html")

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

@app.route("/documentos")
def documentos():
    return render_template("documentos.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")

@app.route("/depoimentos")
def depoimentos():
    return render_template("depoimentos.html")

@app.route("/contato")
def contato():
    return render_template("contato.html")


if __name__ == "__main__":
    app.run(debug=True)
