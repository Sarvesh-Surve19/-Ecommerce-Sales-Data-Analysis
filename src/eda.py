"""Reusable sales, product, country, and customer summaries."""
import pandas as pd

def sales_summary(sales):
    invoices=sales.groupby("invoice",as_index=False)["revenue"].sum()
    return {"total_revenue":float(sales["revenue"].sum()),"invoice_count":int(sales["invoice"].nunique()),"average_order_value":float(invoices["revenue"].mean()),"unique_customers":int(sales["customer_id"].nunique()),"unique_products":int(sales["stock_code"].nunique()),"date_min":str(sales["invoice_date"].min()),"date_max":str(sales["invoice_date"].max())}

def monthly_sales(sales):
    return sales.groupby("invoice_month",as_index=False).agg(revenue=("revenue","sum"),quantity=("quantity","sum"),invoices=("invoice","nunique"))

def country_revenue(sales):
    return sales.groupby("country")["revenue"].agg(["sum","count"]).sort_values("sum",ascending=False)

def product_revenue(sales):
    return sales.groupby(["stock_code","description"],dropna=False).agg(revenue=("revenue","sum"),quantity=("quantity","sum"),invoices=("invoice","nunique")).sort_values("revenue",ascending=False)

def customer_summary(sales):
    return sales.dropna(subset=["customer_id"]).groupby("customer_id").agg(revenue=("revenue","sum"),invoices=("invoice","nunique"),quantity=("quantity","sum"),last_purchase=("invoice_date","max"),first_purchase=("invoice_date","min")).sort_values("revenue",ascending=False)
