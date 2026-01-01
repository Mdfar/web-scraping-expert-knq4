import pandas as pd

def normalize_uom(df): """ Standardizes Units of Measurement for Dubai market comparison. Converts various strings into standard codes (KG, GR, L, UNIT). """ mapping = { 'kilogram': 'KG', 'kg': 'KG', 'gram': 'GR', 'g': 'GR', 'liter': 'L', 'ltr': 'L', 'piece': 'UNIT', 'pc': 'UNIT' } df['unit_std'] = df['unit'].str.lower().map(mapping).fillna('OTHER') return df

def run_pipeline(input_csv): df = pd.read_csv(input_csv) df = normalize_uom(df) df['price'] = pd.to_numeric(df['price'].str.replace(',', ''), errors='coerce') df.to_csv('cleaned_dubai_market_data.csv', index=False)