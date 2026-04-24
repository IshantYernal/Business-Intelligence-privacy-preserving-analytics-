import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(42)

GLOBAL_NOISE = np.random.laplace(0, 1)

from services.masking import mask_data
from services.anonymization import anonymize_data
from services.k_anonymity import apply_k_anonymity



# Utility Loss Calculation


def utility_loss(original_value, protected_value):

    if original_value == 0:
        return 0

    return abs(original_value - protected_value) / original_value



# Privacy Score Calculation


def privacy_score(original_df, protected_df):

    original_cols = set(original_df.columns)
    protected_cols = set(protected_df.columns)

    # Column removal score (for anonymization)
    removed_cols = original_cols - protected_cols
    column_loss_score = len(removed_cols) / len(original_cols)

    # Compare common columns
    common_cols = list(original_cols.intersection(protected_cols))

    original_common = original_df[common_cols]
    protected_common = protected_df[common_cols]

    total_cells = original_common.size

    changed_cells = (original_common != protected_common).sum().sum()

    cell_change_score = changed_cells / total_cells

    # Combine both scores
    final_score = (column_loss_score + cell_change_score) / 2

    return final_score



# Differential Privacy (Noise)


def add_noise(value):

    return value + GLOBAL_NOISE



# Hybrid Privacy Model


def hybrid_privacy_model(df):

    # Step 1 Masking
    df_masked = mask_data(df)

    # Step 2 Anonymization
    df_anonymized = anonymize_data(df_masked)

    # Step 3 K-Anonymity
    df_k = apply_k_anonymity(df_anonymized, k=3)

    # Step 4 Differential Privacy Noise
    df_k["Amount (INR)"] = df_k["Amount (INR)"].apply(add_noise)

    return df_k

# Trade-off Evaluation


def tradeoff_evaluation(original_df, protected_df):

    original_total = original_df["Amount (INR)"].sum()

    protected_total = protected_df["Amount (INR)"].sum()

    utility = utility_loss(original_total, protected_total)

    privacy = privacy_score(original_df, protected_df)

    return {
        "original_total": float(original_total),
        "protected_total": float(protected_total),
        "utility_loss": float(utility),
        "privacy_score": float(privacy)
    }


def evaluate_all_methods(df):

    results = {}

    # Masking
    masked_df = mask_data(df)
    results["Masking"] = tradeoff_evaluation(df, masked_df)

    # Anonymization
    anonymized_df = anonymize_data(df)
    results["Anonymization"] = tradeoff_evaluation(df, anonymized_df)

    # K-Anonymity
    k_df = apply_k_anonymity(df, k=3)
    results["K-Anonymity"] = tradeoff_evaluation(df, k_df)

    # Hybrid Model
    hybrid_df = hybrid_privacy_model(df)
    results["Hybrid Model"] = tradeoff_evaluation(df, hybrid_df)

    generate_tradeoff_graph(results)

    return results



def generate_tradeoff_graph(results):

    methods = []
    privacy_scores = []
    utility_losses = []

    for method, data in results.items():
        methods.append(method)
        privacy_scores.append(data["privacy_score"])
        utility_losses.append(data["utility_loss"])

    plt.figure(figsize=(8,6))

    plt.scatter(privacy_scores, utility_losses)

    for i, method in enumerate(methods):
        plt.text(privacy_scores[i], utility_losses[i], method)

    plt.xlabel("Privacy Score")
    plt.ylabel("Utility Loss")
    plt.title("Privacy vs Utility Trade-off")

    plt.grid(True)

    plt.savefig("privacy_utility_tradeoff.png")

    plt.close()

def adaptive_privacy_selection(df):

    results = evaluate_all_methods(df)

    best_method = None
    best_score = -1

    for method, metrics in results.items():

        privacy = metrics["privacy_score"]
        utility = metrics["utility_loss"]

        final_score = privacy - utility

        if final_score > best_score:
            best_score = final_score
            best_method = method

    return {
        "best_method": best_method,
        "score": best_score,
        "evaluation": results
    }    