from flask import Flask, render_template, request

app = Flask(__name__)


def analyze_product(product):
    from analyzer import analyze_product as run_analysis

    return run_analysis(product)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    product = request.form.get("product", "").strip()

    if not product:
        return render_template("index.html")

    try:
        data = analyze_product(product)
    except Exception as exc:
        data = {
            "reputation": 0,
            "positive": 0,
            "negative": 0,
            "summary": f"Analysis could not be completed right now: {exc}",
            "aspects": {},
            "results": [],
        }

    return render_template(
        "result.html",
        product=product,
        data=data,
    )


if __name__ == "__main__":
    app.run(debug=True)