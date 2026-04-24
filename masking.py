def mask_data(df):
    df = df.copy()

    df["Sender UPI ID"] = df["Sender UPI ID"].apply(
        lambda x: x[:2] + "XXXXXXX@" + x.split("@")[1]
    )

    df["Receiver UPI ID"] = df["Receiver UPI ID"].apply(
        lambda x: x[:2] + "XXXXXXX@" + x.split("@")[1]
    )

    

    return df
