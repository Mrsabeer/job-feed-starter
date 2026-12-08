import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load(os.path.join(os.path.dirname(__file__), "data", "jobs.json"))

@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher_only", "true").lower() != "false"
    results = search(JOBS,
                     city=request.args.get("city"),
                     role_contains=request.args.get("q"),
                     fresher_only=fresher)
    return jsonify(results)

@app.get("/")
def health():
    return {"status": "ok", "try": "/jobs?city=Pune&q=analyst"}
