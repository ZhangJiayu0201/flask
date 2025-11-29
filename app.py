from flask import Flask

app = Flask(__name__)


def get_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9.0 / 5 + 32


@app.route("/f/<celsius>")
def convert_celsius(celsius):
    fahrenheit = get_fahrenheit(float(celsius))
    return f"{fahrenheit:.2f}"


@app.route("/f_text/<celsius>")
def convert_celsius_text(celsius):
    celsius_value = float(celsius)
    fahrenheit = get_fahrenheit(celsius_value)
    return f"{celsius_value} C is equal to {fahrenheit:.2f} F"


if __name__ == "__main__":
    app.run(debug=True)
