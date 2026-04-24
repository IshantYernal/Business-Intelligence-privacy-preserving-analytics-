import pandas as pd

def apply_k_anonymity(df, k=3):
    df = df.copy()

    df["Amount Range"] = pd.cut(
        df["Amount (INR)"],
        bins=[0, 2000, 5000, 10000],
        labels=["Low", "Medium", "High"]
    )

    grouped = df.groupby(["Status", "Amount Range"])
    df_k = grouped.filter(lambda x: len(x) >= k)

    return df_k
