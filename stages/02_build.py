import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

input_path = "download/muv.csv.gz"
output_path = "brick/muv.parquet"

print(f"Reading {input_path}...")
df = pd.read_csv(input_path, compression='gzip')

print("Data loaded. Columns:", df.columns.tolist())

# Basic cleaning
# Remove any unnamed index columns if they exist
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

# Ensure SMILES column exists and rename if necessary to standard 'smiles'
# Common names: 'smiles', 'SMILES', 'mol', 'Molecule'
# Based on typical DeepChem/MoleculeNet data, it's likely 'smiles' or 'SMILES'
# We will standardize to 'smiles'
found_smiles = False
for col in df.columns:
    if col.lower() == 'smiles':
        df.rename(columns={col: 'smiles'}, inplace=True)
        found_smiles = True
        break

if not found_smiles:
    # Try to find a column that looks like SMILES if explicit name isn't found, 
    # but for MUV it is usually 'smiles' or 'mol_id' + 'smiles'
    pass

# Convert to parquet
print(f"Writing to {output_path}...")
table = pa.Table.from_pandas(df)
pq.write_table(table, output_path)

print(f"Build complete. Shape: {df.shape}")
