import pandas as pd

path = r"C:\Users\dell\Downloads\online_retail_II.csv\online_retail_II.csv"
df = pd.read_csv(path, encoding='utf-8')

# ── 1. Clean column names ──────────────────────────────────────
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
# columns are now: invoice, stockcode, description, quantity,
#                  invoicedate, price, customer_id, country

# ── 2. Drop rows missing critical fields ──────────────────────
df = df.dropna(subset=['customer_id', 'description', 'stockcode',
                        'quantity', 'invoicedate', 'price', 'country'])

# ── 3. Remove cancellation invoices (start with 'C') ──────────
df = df[~df['invoice'].astype(str).str.startswith('C')]

# ── 4. Remove bad quantity and price rows ─────────────────────
df = df[df['quantity'] > 0]
df = df[df['price'] > 0]

# ── 5. Fix data types ─────────────────────────────────────────
df['invoicedate'] = pd.to_datetime(df['invoicedate'])
df['customer_id'] = df['customer_id'].astype(int).astype(str)

# ── 6. Engineer new columns ───────────────────────────────────
df['revenue']  = df['quantity'] * df['price']
df['year']     = df['invoicedate'].dt.year
df['month']    = df['invoicedate'].dt.month
df['quarter']  = df['invoicedate'].dt.quarter
df['month_name'] = df['invoicedate'].dt.strftime('%b')  # Jan, Feb...

# ── 7. Final check ────────────────────────────────────────────
print("Clean shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nDate range:", df['invoicedate'].min(), "to", df['invoicedate'].max())
print("\nRevenue sample:\n", df[['quantity','price','revenue']].head())
print("\nDtypes:\n", df.dtypes)

# Export cleaned data for SQL phase
output_path = r"C:\Users\dell\Downloads\retail_clean.csv"
df.to_csv(output_path, index=False)

print("Exported successfully!")
print("Rows:", len(df))
print("Columns:", df.columns.tolist())