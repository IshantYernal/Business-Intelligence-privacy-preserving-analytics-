import random
random.seed(42)

from flask import Flask, jsonify
import pandas as pd
from services.analytics import get_summary
from services.masking import mask_data
from services.anonymization import anonymize_data
from services.k_anonymity import apply_k_anonymity
from config import Config
from flask import render_template
from services.tradeoff import hybrid_privacy_model, tradeoff_evaluation
from services.tradeoff import evaluate_all_methods
from services.tradeoff import adaptive_privacy_selection

app = Flask(__name__)

df = pd.read_csv("data/transactions.csv")

@app.route("/analytics/summary")
def summary():
    return jsonify(get_summary(df))

@app.route("/analytics/masked")
def masked():
    return jsonify(mask_data(df).to_dict(orient="records"))

@app.route("/analytics/anonymized")
def anonymized():
    return jsonify(anonymize_data(df).to_dict(orient="records"))

@app.route("/analytics/k-anonymity")
def k_anonymity():
    return jsonify(apply_k_anonymity(df, k=3).to_dict(orient="records"))

@app.route("/")
def dashboard():
    summary = get_summary(df)
    return render_template("dashboard.html", data=summary)

@app.route("/analytics/hybrid")
def hybrid():

    protected_df = hybrid_privacy_model(df)

    return jsonify(protected_df.to_dict(orient="records"))

@app.route("/analytics/tradeoff")
def tradeoff():

    protected_df = hybrid_privacy_model(df)

    result = tradeoff_evaluation(df, protected_df)

    return jsonify(result)

@app.route("/analytics/evaluation")
def evaluation():

    result = evaluate_all_methods(df)

    return jsonify(result)

@app.route("/analytics/adaptive")
def adaptive():

    result = adaptive_privacy_selection(df)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=8000)
