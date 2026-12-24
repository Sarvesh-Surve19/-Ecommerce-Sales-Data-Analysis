"""Business-aware cleaning and transaction flags for Online Retail II."""
import pandas as pd

def prepare_transactions(raw):
    df=raw.copy()
    before={"rows":int(len(df)),"duplicate_rows":int(df.duplicated().sum()),"missing_cells":int(df.isna().sum().sum())}
    # Keep a traceable copy; flags make cancellations and returns analyzable rather than silently deleting them.
    df["is_cancelled"]=df["invoice"].str.upper().str.startswith("C",na=False)
    df["is_return"]=df["quantity"]<0
    df["is_invalid_price"]=df["unit_price"]<=0
    df["revenue"]=df["quantity"]*df["unit_price"]
    df["invoice_month"]=df["invoice_date"].dt.to_period("M").astype("string")
    df["invoice_year"]=df["invoice_date"].dt.year
    # Standard sales metrics exclude cancellations, returns, and non-positive prices; these remain in the raw/flagged table.
    sales=df[(~df["is_cancelled"]) & (df["quantity"]>0) & (df["unit_price"]>0) & df["invoice_date"].notna()].copy()
    sales=sales.dropna(subset=["invoice","stock_code","description","country"])
    sales=sales.drop_duplicates()
    after={"rows":int(len(sales)),"duplicate_rows":int(sales.duplicated().sum()),"missing_cells":int(sales.isna().sum().sum())}
    audit={"before":before,"after_valid_sales":after,"cancelled_rows":int(df["is_cancelled"].sum()),"return_rows":int(df["is_return"].sum()),"non_positive_price_rows":int(df["is_invalid_price"].sum()),"unknown_customer_rows":int(df["customer_id"].isna().sum())}
    return df,sales,audit
