from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", current_page="home")

@app.route("/about")
def about():
    return render_template("about.html", current_page="about")

@app.route("/contact")
def contact():
    return render_template("contact.html", current_page="contact")

@app.route("/product")
def product():
    return render_template("product.html", current_page="product")

@app.route("/news")
def news():
    return render_template("news.html", current_page="news")

@app.route("/news_detail")
def news_detail():
    return render_template("news_detail.html", current_page="news_detail")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)