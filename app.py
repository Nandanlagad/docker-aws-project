from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to My Docker Project!</h1>
    <h2>Application deployed successfully on AWS EC2.</h2>
    <p>Powered by Python, Flask and Docker.</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
