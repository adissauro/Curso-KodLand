# Importar
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Conteúdo da página
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades Dinâmicas
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')

    if button_python:
        return redirect("https://github.com/adissauro")

    if button_discord:
        return redirect("https://gd.games/ArthurFamiRexDev")

    return render_template('index.html')


if __name__ == "__main__":
    app.run(debug=True)
