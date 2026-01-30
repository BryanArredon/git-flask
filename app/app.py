from flask import Flask

app = Flask(__name__)


@app.route('/')
def hola_mundo():
    return '¡Hola, Mundo!'

@app.route('/saludo')
def saludo():
    return '¡Bienvenido a mi aplicación Flask!'

if __name__ == '__main__':
    app.run(debug=True)