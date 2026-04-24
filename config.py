import os

class Config:
    # App settings
    DEBUG = True
    HOST = "127.0.0.1"
    PORT = 5000

    # File paths
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DATA_PATH = os.path.join(BASE_DIR, "data", "transactions.csv")

    # Privacy settings
    DEFAULT_K = 3

    # Generalization bins for K-anonymity
    AMOUNT_BINS = [0, 2000, 5000, 10000]
    AMOUNT_LABELS = ["Low", "Medium", "High"]
