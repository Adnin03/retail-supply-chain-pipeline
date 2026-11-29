import os
import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw_dir = os.path.join(base_dir, "data", "raw_batches")
processed_dir = os.path.join(base_dir, "data", "processed")
assets_dir = os.path.join(base_dir, "assets")
product_master_path = os.path.join(base_dir, "data", "product_master.csv")

os.makedirs(processed_dir, exist_ok=True)
os.makedirs(assets_dir, exist_ok=True)

batch_files = sorted(glob.glob(os.path.join(raw_dir, "*.csv")))
print(f"📂 Processing {len(batch_files)} raw batch files...")

CANONICAL_MAPPING = {
    'transaction_id': 'transaction_id',
    'id_transaksi': 'transaction_id',
    'tx_number': 'transaction_id',
    'tx_id': 'transaction_id',
    
    'transaction_date': 'timestamp',
    'tgl_transaksi': 'timestamp',
    'date_time': 'timestamp',
    'date': 'timestamp',
    
    'branch_name': 'branch',
    'nama_cabang': 'branch',
    'store_location': 'branch',
    'branch_location': 'branch',
    
    'product_sku': 'product_id',
    'kode_sku': 'product_id',
    'item_id': 'product_id',
    'sku': 'product_id',
    
    'qty_sold': 'quantity',
    'jumlah_terjual': 'quantity',
    'units_sold': 'quantity',
    'quantity': 'quantity',
    
    'unit_price_idr': 'unit_price',
    'harga_satuan_rp': 'unit_price',
    'price_per_unit': 'unit_price',
    'selling_price': 'unit_price',
    
    'payment_method': 'payment_method',
    'metode_bayar': 'payment_method',
    'payment_type': 'payment_method',
    'payment': 'payment_method',
}

def normalize_and_ingest(file_path):
    df = pd.read_csv(file_path)
    clean_cols = {col: CANONICAL_MAPPING.get(col.strip().lower(), col) for col in df.columns}
    df = df.rename(columns=clean_cols)
    df["batch_file"] = os.path.basename(file_path)
    return df

normalized_dfs = [normalize_and_ingest(f) for f in batch_files]
df_consolidated = pd.concat(normalized_dfs, ignore_index=True)

# Feature Engineering
df_consolidated['timestamp'] = pd.to_datetime(df_consolidated['timestamp'])
df_consolidated['date'] = df_consolidated['timestamp'].dt.date
df_consolidated['day_name'] = df_consolidated['timestamp'].dt.day_name()
df_consolidated['hour'] = df_consolidated['timestamp'].dt.hour
df_consolidated['week_number'] = df_consolidated['timestamp'].dt.isocalendar().week

df_products = pd.read_csv(product_master_path)
df_enriched = df_consolidated.merge(
    df_products[['product_id', 'product_name', 'category', 'unit_cost_idr', 'target_min_stock']],
    on='product_id',
    how='left'
)

df_enriched['total_revenue'] = df_enriched['quantity'] * df_enriched['unit_price']
df_enriched['total_cogs'] = df_enriched['quantity'] * df_enriched['unit_cost_idr']
df_enriched['gross_profit'] = df_enriched['total_revenue'] - df_enriched['total_cogs']
df_enriched['gross_margin_pct'] = ((df_enriched['gross_profit'] / df_enriched['total_revenue']) * 100).round(2)

output_csv = os.path.join(processed_dir, "retail_sales_consolidated.csv")
df_enriched.to_csv(output_csv, index=False)
print(f"✅ Saved clean sales dataset: {output_csv} ({len(df_enriched):,} rows)")

# Inventory Health
sku_summary = df_enriched.groupby(['branch', 'product_id', 'product_name', 'category', 'target_min_stock']).agg(
    total_units_sold=('quantity', 'sum'),
    total_revenue=('total_revenue', 'sum'),
    total_profit=('gross_profit', 'sum')
).reset_index()

sku_summary['initial_allocated_stock'] = sku_summary['target_min_stock'] * 3
sku_summary['estimated_current_stock'] = sku_summary['initial_allocated_stock'] - sku_summary['total_units_sold']
sku_summary['stock_coverage_ratio'] = (sku_summary['estimated_current_stock'] / sku_summary['target_min_stock']).round(2)

def classify_stock(row):
    if row['estimated_current_stock'] <= row['target_min_stock'] * 0.5:
        return 'Critical Stockout Risk'
    elif row['estimated_current_stock'] <= row['target_min_stock']:
        return 'Low Stock (Reorder Needed)'
    elif row['estimated_current_stock'] > row['target_min_stock'] * 2.5:
        return 'Slow-Moving / Overstock'
    else:
        return 'Healthy Stock'

sku_summary['stock_health_status'] = sku_summary.apply(classify_stock, axis=1)
inv_csv = os.path.join(processed_dir, "inventory_health_consolidated.csv")
sku_summary.to_csv(inv_csv, index=False)
print(f"✅ Saved inventory health: {inv_csv}")

# Charts
fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
branch_rev = (df_enriched.groupby('branch')['total_revenue'].sum() / 1e6).sort_values(ascending=True)
bars = ax.barh(branch_rev.index, branch_rev.values, color=['#264653', '#E76F51', '#2A9D8F', '#0D3B3A'], height=0.55)
for bar in bars:
    w = bar.get_width()
    ax.text(w + 1, bar.get_y() + bar.get_height()/2, f"Rp {w:,.1f} M", va='center', fontweight='bold', fontsize=9)
ax.set_title("Gross Revenue by Regional Branch (Weeks 1 - 3)", fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel("Total Revenue (Million IDR)", fontsize=10)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, "01_revenue_by_branch.png"))
plt.close()

fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
cat_margin = df_enriched.groupby('category')['gross_margin_pct'].mean().sort_values(ascending=True)
bars2 = ax.barh(cat_margin.index, cat_margin.values, color='#2A9D8F', height=0.55)
for bar in bars2:
    w = bar.get_width()
    ax.text(w + 0.5, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", va='center', fontweight='bold', fontsize=9)
ax.set_title("Average Gross Profit Margin % by Category", fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel("Gross Margin (%)", fontsize=10)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, "02_margin_by_category.png"))
plt.close()

fig, ax = plt.subplots(figsize=(10, 4), dpi=300)
hourly = df_enriched.groupby('hour')['quantity'].sum()
ax.plot(hourly.index, hourly.values, marker='o', color='#0D3B3A', linewidth=2.5, markersize=5)
ax.fill_between(hourly.index, hourly.values, color='#2A9D8F', alpha=0.15)
ax.set_title("Hourly Transaction Volume: Peak Shopping Windows", fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel("Hour of Day (24h)", fontsize=10)
ax.set_ylabel("Total Units Sold", fontsize=10)
ax.set_xticks(range(8, 22))
ax.grid(axis='y', linestyle='--', alpha=0.4)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, "03_hourly_traffic.png"))
plt.close()

print("🎉 ETL execution completed successfully! All datasets and charts ready.")
