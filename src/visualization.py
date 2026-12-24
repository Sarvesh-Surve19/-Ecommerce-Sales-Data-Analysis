"""Create publication-ready charts from the calculated retail summaries."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

def create_charts(sales, rfm, output_dir):
    output_dir=Path(output_dir); output_dir.mkdir(parents=True,exist_ok=True)
    sns.set_theme(style="whitegrid",context="notebook",palette="colorblind")
    monthly=sales.groupby("invoice_month",as_index=False)["revenue"].sum()
    plt.figure(figsize=(13,5)); sns.lineplot(data=monthly,x="invoice_month",y="revenue",marker="o"); plt.title("Monthly Revenue Trend"); plt.xlabel("Invoice month"); plt.ylabel("Revenue"); plt.xticks(rotation=45); plt.tight_layout(); plt.savefig(output_dir/"monthly_sales_trend.png",dpi=160); plt.close()
    countries=sales.groupby("country")["revenue"].sum().nlargest(10).sort_values()
    plt.figure(figsize=(9,6)); countries.plot(kind="barh"); plt.title("Top 10 Countries by Revenue"); plt.xlabel("Revenue"); plt.ylabel("Country"); plt.tight_layout(); plt.savefig(output_dir/"top_10_countries_revenue.png",dpi=160); plt.close()
    products=sales.groupby("description")["revenue"].sum().nlargest(10).sort_values()
    plt.figure(figsize=(10,7)); products.plot(kind="barh"); plt.title("Top 10 Products by Revenue"); plt.xlabel("Revenue"); plt.ylabel("Product"); plt.tight_layout(); plt.savefig(output_dir/"top_10_products_revenue.png",dpi=160); plt.close()
    plt.figure(figsize=(9,5)); sns.histplot(sales["revenue"],bins=100,kde=False); plt.xlim(0,sales["revenue"].quantile(.99)); plt.title("Transaction Revenue Distribution (99th Percentile View)"); plt.xlabel("Transaction revenue"); plt.ylabel("Number of transactions"); plt.tight_layout(); plt.savefig(output_dir/"sales_distribution.png",dpi=160); plt.close()
    sample=sales.sample(min(100000,len(sales)),random_state=42)
    plt.figure(figsize=(9,6)); sns.scatterplot(data=sample,x="quantity",y="revenue",alpha=.25,s=14); plt.xlim(0,sample["quantity"].quantile(.99)); plt.ylim(0,sample["revenue"].quantile(.99)); plt.title("Quantity versus Revenue (99th Percentile View)"); plt.xlabel("Quantity"); plt.ylabel("Revenue"); plt.tight_layout(); plt.savefig(output_dir/"quantity_vs_revenue.png",dpi=160); plt.close()
    plt.figure(figsize=(8,5)); sns.boxplot(x=sales["revenue"].clip(upper=sales["revenue"].quantile(.99))); plt.title("Transaction Revenue Box Plot (Capped at 99th Percentile)"); plt.xlabel("Revenue"); plt.tight_layout(); plt.savefig(output_dir/"revenue_boxplot.png",dpi=160); plt.close()
    corr=sales[["quantity","unit_price","revenue"]].corr(); plt.figure(figsize=(7,5)); sns.heatmap(corr,annot=True,fmt=".2f",cmap="vlag",center=0,square=True); plt.title("Quantity, Price, and Revenue Correlation"); plt.tight_layout(); plt.savefig(output_dir/"correlation_heatmap.png",dpi=160); plt.close()
    seg=rfm["segment"].value_counts().sort_values(); plt.figure(figsize=(8,5)); seg.plot(kind="barh"); plt.title("Customer Segmentation by RFM Segment"); plt.xlabel("Number of customers"); plt.ylabel("Segment"); plt.tight_layout(); plt.savefig(output_dir/"customer_segments.png",dpi=160); plt.close()
