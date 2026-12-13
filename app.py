
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ashis FF Likes</title>
<style>
body {
    background: #100909;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 25px 12px;
}
.card {
    max-width: 400px;
    margin: 30px auto;
    padding: 25px;
    background: #211515;
    border: 2px solid #ff542e;
    border-radius: 20px;
}
h1 { color: #ff542e; }
input, select, button {
    width: 100%;
    padding: 14px;
    margin: 12px 0;
    box-sizing: border-box;
    border-radius: 9px;
}
input, select {
    background: #302020;
    color: white;
    border: 1px solid #ff542e;
}
button {
    background: #ff542e;
    color: white;
    border: 0;
    font-weight: bold;
}
.result {
    background: #38221b;
    padding: 15px;
    border-radius: 10px;
}
</style>
</head>
<body>
<div class="card">
<h1>🔥 ASHIS FF LIKES</h1>
<p>FREE FIRE LIKES DEMO</p>

<form method="POST">
<input name="uid" placeholder="Enter Player UID"
required pattern="[0-9]+">

<select name="region">
<option value="IND">India</option>
<option value="SG">Singapore</option>
<option value="BR">Brazil</option>
<option value="ID">Indonesia</option>
<option value="BD">Bangladesh</option>
<option value="ME">Middle East</option>
</select>

<button type="submit">SEND REQUEST</button>
</form>

{% if result %}
<div class="result">
<h3>REQUEST RECEIVED</h3>
UID: {{ uid }}<br>
Region: {{ region }}<br>
No actual likes were sent.
</div>
{% endif %}

<p>Unofficial Fan-Made Demo</p>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = False
    uid = ""
    region = ""

    if request.method == "POST":
        uid = request.form.get("uid", "")
        region = request.form.get("region", "")
        result = True

    return render_template_string(
        HTML, result=result, uid=uid, region=region
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
