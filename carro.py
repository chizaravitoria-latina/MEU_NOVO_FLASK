from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Meu Site</title>
    </head>

    <body>
        <h1>Olá! 👋</h1>
        <p>Esse site foi criado usando Python e Flask!</p>

        <button onclick="alert('Você clicou! 🎉')">
            Clique aqui
        </button>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)