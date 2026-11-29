import os
import random
import datetime
import pandas as pd
import numpy as np

# Set deterministic seed for reproducibility
random.seed(42)
np.random.seed(42)

# Load product master
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
product_master_path = os.path.join(base_dir, "data", "product_master.csv")
df_products = pd.read_csv(product_master_path)

raw_batches_dir = os.path.join(base_dir, "data", "raw_batches")
incoming_dir = os.path.join(base_dir, "data", "incoming_week4_batch")
os.makedirs(raw_batches_dir, exist_ok=True)
os.makedirs(incoming_dir, exist_ok=True)

# Define Branch Schemas (Deliberate Schema Drift / Inconsistent Column Names)
branch_configs = {
    "Jakarta": {
        "branch_name": "Jakarta - Central Megastore",
        "file_prefix": "jakarta",
        "weight": 1.35,  # Higher volume
        "payment_weights": [0.45, 0.35, 0.15, 0.05], # QRIS, Credit, Debit, Cash
        "columns": {
            "tx_id": "Transaction_ID",
            "date": "Transaction_Date",
            "branch": "Branch_Name",
            "sku": "Product_SKU",
            "qty": "Qty_Sold",
            "price": "Unit_Price_IDR",
            "payment": "Payment_Method"
        }
    },
    "Surabaya": {
        "branch_name": "Surabaya - Trade Hub",
        "file_prefix": "surabaya",
        "weight": 1.15,
        "payment_weights": [0.30, 0.15, 0.35, 0.20], # QRIS, Credit, Debit, Cash
        "columns": {
            "tx_id": "ID_Transaksi",
            "date": "Tgl_Transaksi",
            "branch": "Nama_Cabang",
            "sku": "Kode_SKU",
            "qty": "Jumlah_Terjual",
            "price": "Harga_Satuan_Rp",
            "payment": "Metode_Bayar"
        }
    },
    "Bandung": {
        "branch_name": "Bandung - City Mart",
        "file_prefix": "bandung",
        "weight": 0.95,
        "payment_weights": [0.55, 0.10, 0.20, 0.15], # QRIS, Credit, Debit, Cash
        "columns": {
            "tx_id": "Tx_Number",
            "date": "Date_Time",
            "branch": "Store_Location",
            "sku": "Item_ID",
            "qty": "Units_Sold",
            "price": "Price_Per_Unit",
            "payment": "Payment_Type"
        }
    },
    "Medan": {
        "branch_name": "Medan - Regional Depot",
        "file_prefix": "medan",
        "weight": 0.85,
        "payment_weights": [0.20, 0.10, 0.40, 0.30], # QRIS, Credit, Debit, Cash
        "columns": {
            "tx_id": "tx_id",
            "date": "date",
            "branch": "branch_location",
            "sku": "sku",
            "qty": "quantity",
            "price": "selling_price",
            "payment": "payment"
        }
    }
}

payment_methods = ["QRIS / E-Wallet", "Credit Card", "Debit Card", "Cash"]

# Generate 4 Weeks of data (October 2024)
start_date = datetime.date(2024, 10, 1)

def generate_week_data(week_num, branch_key, config):
    tx_list = []
    week_start = start_date + datetime.timedelta(days=(week_num - 1) * 7)
    
    # Base number of transactions per branch per week
    base_tx_count = int(random.randint(650, 850) * config["weight"])
    
    for i in range(1, base_tx_count + 1):
        # Pick date within the week
        day_offset = random.randint(0, 6)
        tx_date = week_start + datetime.timedelta(days=day_offset)
        # Random time
        hour = random.choices(range(8, 22), weights=[2,3,4,6,8,7,6,5,8,12,14,12,6,3])[0]
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        dt_str = f"{tx_date.strftime('%Y-%m-%d')} {hour:02d}:{minute:02d}:{second:02d}"
        
        # Pick product
        prod = df_products.sample(1).iloc[0]
        sku = prod["product_id"]
        base_price = int(prod["base_retail_price_idr"])
        
        # Quantity (mostly 1-3, occasional bulk 4-8)
        qty = random.choices([1, 2, 3, 4, 5, 8], weights=[50, 25, 12, 6, 4, 3])[0]
        
        # Small random promotion/discount variation (+/- 0% to 5%)
        discount = random.choices([0, 0, 0, 0.05, 0.10], weights=[70, 10, 10, 7, 3])[0]
        unit_price = int(base_price * (1 - discount))
        
        payment = random.choices(payment_methods, weights=config["payment_weights"])[0]
        tx_id_str = f"TX-{branch_key[:3].upper()}-W{week_num:02d}-{i:05d}"
        
        tx_list.append({
            config["columns"]["tx_id"]: tx_id_str,
            config["columns"]["date"]: dt_str,
            config["columns"]["branch"]: config["branch_name"],
            config["columns"]["sku"]: sku,
            config["columns"]["qty"]: qty,
            config["columns"]["price"]: unit_price,
            config["columns"]["payment"]: payment
        })
        
    return pd.DataFrame(tx_list)

print("🚀 Generating Multi-Branch Retail Transactions...")

# Generate Weeks 1, 2, 3 into data/raw_batches/
for w in [1, 2, 3]:
    for branch_key, config in branch_configs.items():
        df_batch = generate_week_data(w, branch_key, config)
        fname = f"week_{w:02d}_{config['file_prefix']}.csv"
        fpath = os.path.join(raw_batches_dir, fname)
        df_batch.to_csv(fpath, index=False)
        print(f"  [+] Saved {fname} ({len(df_batch)} transactions)")

# Generate Week 4 into data/incoming_week4_batch/ (Simulated new live batch for later testing!)
for branch_key, config in branch_configs.items():
    df_batch = generate_week_data(4, branch_key, config)
    fname = f"week_04_{config['file_prefix']}.csv"
    fpath = os.path.join(incoming_dir, fname)
    df_batch.to_csv(fpath, index=False)
    print(f"  [+] Saved incoming live test batch: {fname} ({len(df_batch)} transactions)")

print("\n✨ All raw branch transaction batches successfully generated!")
