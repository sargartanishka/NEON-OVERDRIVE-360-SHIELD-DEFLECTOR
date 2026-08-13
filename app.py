from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Runs the Python web server locally on port 5001
    print("\n🚀 Neon Overdrive Server running at http://127.0.0.1:5001/\n")
    app.run(debug=True, port=5001)