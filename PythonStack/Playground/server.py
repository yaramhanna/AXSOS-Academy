from flask import Flask, render_template

app = Flask(__name__)
@app.route('/play')
@app.route('/play/<int:x>')
@app.route('/play/<int:x>/<string:color>')

def play(x= 3, color= "#9fc5f8"):
    return render_template("playground.html", num_boxes = x, box_color = color)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
