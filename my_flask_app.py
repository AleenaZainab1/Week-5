from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Aleena!"

@app.route("/about")
def about():
    return "Hello About"

if __name__ == "__main__":
    # Print all routes before starting
    print("Available routes:")
    for rule in app.url_map.iter_rules():
        print(rule)

    app.run(debug=True)

