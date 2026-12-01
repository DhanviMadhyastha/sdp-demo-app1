cat << 'EOF' > app.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from sdp-demo-app1!"

@app.route("/table2")
def table_of_two():
    lines = [f"2 x {i} = {2 * i}" for i in range(1, 11)]
    return "<br>".join(lines)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
EOF
