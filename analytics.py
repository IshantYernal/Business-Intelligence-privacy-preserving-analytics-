def get_summary(df):
    return {
        "total_transactions": len(df),
        "total_amount": df["Amount (INR)"].sum(),
        "average_amount": df["Amount (INR)"].mean(),
        "successful_transactions": len(df[df["Status"] == "SUCCESS"]),
        "failed_transactions": len(df[df["Status"] == "FAILED"])
    }
