from flask import Flask
app = Flask(_name_)
@app.route("/")
def inicio():
    return "<h1>Hola, Flask</h1>"