def anonymize_data(df):
    df = df.copy()
    df.drop(columns=[
        "Sender Name",
        "Receiver Name",
        "Sender UPI ID",
        "Receiver UPI ID",
        "Transaction ID"
    ], inplace=True)
    return df
