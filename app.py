from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "AWS Backend Successfully Deployed",
        "name": "Ahmad Riaz",
        "registration": "inft231101090"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
