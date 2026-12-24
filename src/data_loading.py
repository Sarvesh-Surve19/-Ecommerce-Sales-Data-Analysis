"""Load and combine the two sheets of the supplied Online Retail II workbook."""
from pathlib import Path
import pandas as pd

SHEETS=["Year 2009-2010","Year 2010-2011"]
RENAME={"Customer ID":"customer_id","InvoiceDate":"invoice_date","StockCode":"stock_code","Description":"description","Quantity":"quantity","Price":"unit_price","Country":"country","Invoice":"invoice"}

def load_raw_data(path=None, cache=True):
    path=Path(path or Path(__file__).resolve().parents[1]/"data/raw/online_retail_II.xlsx")
    if not path.exists(): raise FileNotFoundError(f"Workbook not found: {path}. Place online_retail_II.xlsx in data/raw/")
    cache_path=path.parent.parent/"processed/combined_retail.pkl"
    if cache and cache_path.exists() and cache_path.stat().st_mtime >= path.stat().st_mtime:
        return pd.read_pickle(cache_path)
    frames=[]
    for sheet in SHEETS:
        frame=pd.read_excel(path,sheet_name=sheet,engine="openpyxl")
        frame=frame.rename(columns=RENAME)
        frame["source_sheet"]=sheet
        frames.append(frame)
    data=pd.concat(frames,ignore_index=True)
    data["invoice_date"]=pd.to_datetime(data["invoice_date"],errors="coerce")
    data["invoice"]=data["invoice"].astype("string").str.strip()
    data["stock_code"]=data["stock_code"].astype("string").str.strip()
    data["description"]=data["description"].astype("string").str.strip().str.replace(r"\s+"," ",regex=True)
    data["country"]=data["country"].astype("string").str.strip()
    cache_path.parent.mkdir(parents=True,exist_ok=True)
    data.to_pickle(cache_path)
    return data
