from flask import Flask
import logging


app = Flask(__name__)

logging.basicConfig( filename="app.log", level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


@app.route("/")
def home():
    app.logger.info("Home page accessed")
    return " Hello from ELK demo page"

@app.route("/error")
def error():
    app.logger.error("Something went wrong")
    return " Error logged", 500



if __name__ == "__main__":
    app.run(host="0.0.0.0", port="8080")
