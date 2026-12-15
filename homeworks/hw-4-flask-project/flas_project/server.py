from flask import Flask
from flask import jsonify
from dotenv import dotenv_values
from flask import request
from controllers import operation, multiply, divide

app = Flask(__name__)


@app.route("/")
def server_info():
    return "My server"


@app.route("/author")
def author():
    author = {
        "name": "Elizaveta",
        "course": "2",
        "age": 19,
    }
    return jsonify(author)

@app.route("/sum")
def runner():
    a = request.args.get('a', type = int)
    b = request.args.get('b', type = int)
    return jsonify({'sum': operation(a, b)})

@app.route("/multiply")
def multiplication():
    a = request.args.get('a', type = int)
    b = request.args.get('b', type = int)

    return jsonify({'result': multiply(a, b)})

@app.route("/divide")
def divison():
    a = request.args.get('a', type = float)
    b = request.args.get('b', type = float)

    if (a is None or b is None):
        return jsonify({'error': 'Введите два числа'}), 400

    if b == 0:
        return jsonify({'error': 'На ноль делить нельзя'}), 400

    return jsonify({'result': divide(a, b)})

def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return config["PORT"]
    return 5000



if __name__ == "__main__":
    app.run(debug=True, port=get_port())
