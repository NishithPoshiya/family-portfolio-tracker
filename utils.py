import pandas as pd
import yfinance as yf


def process_zerodha(file):
    df = pd.read_csv(file)

    df = df.rename(columns={
        "Instrument": "symbol",
        "Qty.": "quantity",
        "Avg. cost": "avg_price"
    })

    df = df[["symbol", "quantity", "avg_price"]]
    return df


def process_groww(file):
    df = pd.read_csv(file)

    df = df.rename(columns={
        "Stock Name": "symbol",
        "Quantity": "quantity",
        "Average Price": "avg_price"
    })

    df = df[["symbol", "quantity", "avg_price"]]
    return df


def aggregate_holdings(df):
    grouped = df.groupby("symbol").apply(
        lambda x: pd.Series({
            "quantity": x["quantity"].sum(),
            "avg_price": (x["quantity"] * x["avg_price"]).sum() / x["quantity"].sum()
        })
    ).reset_index()

    return grouped


def fetch_prices(df):
    prices = []

    for symbol in df["symbol"]:
        try:
            ticker = yf.Ticker(symbol + ".NS")
            price = ticker.history(period="1d")["Close"].iloc[-1]
        except:
            price = 0

        prices.append(price)

    df["current_price"] = prices
    return df


def calculate_metrics(df):
    df["invested"] = df["quantity"] * df["avg_price"]
    df["current_value"] = df["quantity"] * df["current_price"]
    df["pnl"] = df["current_value"] - df["invested"]

    return df