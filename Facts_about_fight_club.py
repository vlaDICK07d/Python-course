from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    return f"<h1>Бойцовский клуб (фильм)</h1><p>«Бойцо́вский клуб» (англ. Fight Club) — американский<br>психологический триллер 1999 года режиссёра Дэвида Финчера по мотивам одноимённого романа Чака Паланика, <br>вышедшего тремя годами ранее."

app.run(debug=True)
