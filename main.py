from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "¡Hola desde Flask en Vercel!"})


if __name__ == "__main__":
    app.run()
