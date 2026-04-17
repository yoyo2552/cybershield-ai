from flask import Flask, request, render_template_string
import re

app = Flask(__name__)

def analyze(text):
    score = 0
    reasons = []

    text_lower = text.lower()

    if "urgent" in text_lower:
        score += 20
        reasons.append("Mot suspect : urgent")

    if re.findall(r'https?://\S+', text):
        score += 30
        reasons.append("Lien détecté")

    if text.isupper() and len(text) > 10:
        score += 10
        reasons.append("Texte en majuscules")

    if score >= 70:
        verdict = "🚨 PHISHING"
    elif score >= 40:
        verdict = "⚠️ suspect"
    else:
        verdict = "✅ sûr"

    return score, verdict, reasons


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>CyberShield AI</title>
</head>
<body style="font-family:Arial; text-align:center; background:#0f172a; color:white;">

<h1>🛡️ CyberShield AI</h1>

<form method="POST">
    <textarea name="text" style="width:70%; height:150px;"></textarea><br><br>
    <button>Analyser</button>
</form>

{% if result %}
    <h2>{{ result[0] }}/100</h2>
    <h3>{{ result[1] }}</h3>

    <ul>
    {% for r in result[2] %}
        <li>{{ r }}</li>
    {% endfor %}
    </ul>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        result = analyze(request.form["text"])
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)