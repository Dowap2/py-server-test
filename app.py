from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "간단한 Python API 서버입니다."

@app.route("/ping", methods=["GET"])
def ping():
    return "pong"

@app.route("/user", methods=["GET"])
def get_user():
    user = {
        "name": "oh",
        "age": 28,
    }
    return jsonify(user)

@app.route("/echo", methods=["POST"])
def echo():
    json_data = request.get_json(silent=True)

    if json_data is not None:
        return jsonify({"received": json_data, "type": "json"})

    form_data = request.form.to_dict()

    return jsonify({"received": form_data, "type": "form-data"})

if __name__ == "__main__":
    app.run(debug=True)