"""RFM customer segmentation using actual transaction history."""
import pandas as pd

def build_rfm(sales):
    known=sales.dropna(subset=["customer_id"]).copy()
    snapshot=known["invoice_date"].max()+pd.Timedelta(days=1)
    rfm=known.groupby("customer_id").agg(recency_days=("invoice_date",lambda x:(snapshot-x.max()).days),frequency=("invoice","nunique"),monetary=("revenue","sum"))
    # Rank before qcut so tied values do not make the bin edges ambiguous.
    rfm["r_score"]=pd.qcut(rfm["recency_days"].rank(method="first"),4,labels=[4,3,2,1]).astype(int)
    rfm["f_score"]=pd.qcut(rfm["frequency"].rank(method="first"),4,labels=[1,2,3,4]).astype(int)
    rfm["m_score"]=pd.qcut(rfm["monetary"].rank(method="first"),4,labels=[1,2,3,4]).astype(int)
    def label(row):
        if row.r_score>=3 and row.f_score>=3 and row.m_score>=3: return "Champions"
        if row.r_score<=2 and row.f_score>=3: return "At risk"
        if row.f_score>=3 or row.m_score>=3: return "Loyal / high value"
        return "Developing"
    rfm["segment"]=rfm.apply(label,axis=1)
    return rfm.sort_values("monetary",ascending=False)
