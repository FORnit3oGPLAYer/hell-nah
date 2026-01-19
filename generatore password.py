from flask import Flask
import random
app = Flask(__name__)
@app.route("/ciao")
def psw(lunghezza=12):
    elements = "qwertyuiopasdfghjklzxcvbnm1234567890ìè+òàù.,-QWERTYUIOPASDFGHJKLZXCVBNM!$%&/()=?^*°§;:_"
    password = ""

    for _ in range(lunghezza):
        password += random.choice(elements)

    return password

print(psw())
app.run(debug=True)