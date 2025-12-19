from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "🚀 Full DevOps Pipeline on Azure is WORKING!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
