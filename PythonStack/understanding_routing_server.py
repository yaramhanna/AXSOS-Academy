from flask import Flask
app = Flask (__name__)


@app.route("/")
def hello():
    return "Hello World!"

@app.route("/Champion")
def champion():
    return "Champion!"

@app.route("/say/<name>")
def say(name):
    return "Hi" + " " + name + "!"

@app.route("/repeat/<time>/<word>")
def repeat(time, word):
    time = int(time)
    return (word + " ") * time

if __name__ == "__main__":
    app.run(debug = True)