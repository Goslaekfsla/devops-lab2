app = Flask(__name__)

@app.route("/")
def main():
    return "<p>Hello from Docker & Kubernetes!</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port="5000")