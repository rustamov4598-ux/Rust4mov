from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')
@app.route('/misali')
def misali():
    return render_template('misali.html')
if __name__ == '__main__':
    app.run(debug=True)