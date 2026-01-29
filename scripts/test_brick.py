import pyarrow.parquet as pq
import json
import os
import sys

def check_file_exists(path):
    if not os.path.exists(path):
        print(f"Error: File {path} not found.")
        sys.exit(1)

def validate_parquet(path):
    try:
        table = pq.read_table(path)
        print(f"Parquet file {path} is valid. Schema:")
        print(table.schema)
        if table.num_rows == 0:
            print("Error: Parquet file is empty.")
            sys.exit(1)
    except Exception as e:
        print(f"Error reading parquet file: {e}")
        sys.exit(1)

def validate_jsonld(path):
    try:
        with open(path, 'r') as f:
            json.load(f)
        print(f"JSON-LD file {path} is valid JSON.")
    except Exception as e:
        print(f"Error reading JSON-LD file {path}: {e}")
        sys.exit(1)

def main():
    print("Running tests...")
    check_file_exists("brick/muv.parquet")
    check_file_exists(".bb/brick.jsonld")
    check_file_exists(".bb/provenance.jsonld")
    check_file_exists(".bb/datapackage.json")

    validate_parquet("brick/muv.parquet")
    validate_jsonld(".bb/brick.jsonld")
    validate_jsonld(".bb/provenance.jsonld")
    validate_jsonld(".bb/datapackage.json")
    
    print("All tests passed.")

if __name__ == "__main__":
    main()
