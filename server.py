from flask import Flask, render_template, request, jsonify
from network_scan import execute_scan
from rule_engine import evaluate_rules

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/run-scan", methods=["POST"])
def run_scan():
    payload = request.get_json()
    target = payload.get("target")
    mode = payload.get("mode")
    results = execute_scan(target, mode)
    return jsonify({"scan_output": results})

@app.route("/check-firewall", methods=["POST"])
def check_firewall():
    data = request.json
    rule_set = data.get("rules")
    incoming = data.get("traffic")
    decision = evaluate_rules(rule_set, incoming)
    return jsonify(decision)

if __name__ == "__main__":
    app.run(debug=True)
