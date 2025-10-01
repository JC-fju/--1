from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # render_template 會去找 templates/index.html
    return render_template("index.html", title="首頁", message="Hello Flask!")

if __name__ == "__main__":
    app.run(debug=True)