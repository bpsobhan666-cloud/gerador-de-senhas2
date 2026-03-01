from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

@app.route("/", methods=["GET", "POST"])
def home():
    senha = ""
    if request.method == "POST":
        tamanho = int(request.form.get("tamanho"))
        senha = gerar_senha(tamanho)
    return render_template("index.html", senha=senha)

if __name__ == "__main__":
    app.run(debug=True)
