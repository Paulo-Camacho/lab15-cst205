# Paulo Camacho
# CST 205 — Multimedia Programming
# Date: March 2026
# Description: Basic Flask web app with acronyms and Bootstrap

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # return '''
    # <h1>Favorite Acronyms</h1>
    # <p>Paulo C. : GNU (GNU's Not Unix — a recursive acronym for a free software operating system)</p>
    # <p>Juan . : NATO (North Atlantic Treaty Organization)</p>
    # <p> : ASAP (As Soon As Possible)</p>
    # '''

    return render_template('template.html')

@app.route('/paulo')
def paulo():
    return render_template('template.html')

if __name__ == '__main__':
    app.run(debug=True)
