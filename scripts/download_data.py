
import wfdb
import os
from pathlib import Path

def download_data():
    base_dir = Path("data")
    base_dir.mkdir(exist_ok=True)
    
    # 1. MITDB
    mit_dir = base_dir / "mitdb_data"
    mit_dir.mkdir(exist_ok=True)
    
    mit_records = ["100", "101", "102", "103", "104", "105", "106", "107", "108"]
    
    print(f"Downloading {len(mit_records)} MITDB records to {mit_dir}...")
    for rec in mit_records:
        try:
            # Check if already exists
            if not (mit_dir / f"{rec}.hea").exists():
                wfdb.dl_database("mitdb", str(mit_dir), records=[rec])
                print(f"  + Downloaded MITDB {rec}")
        except Exception as e:
            print(f"  - Failed MITDB {rec}: {e}")
    print("[SUCCESS] MITDB download process finished.")

    # 2. AFDB
    af_dir = base_dir / "afdb_data"
    af_dir.mkdir(exist_ok=True)
    
    # AFDB records from afdb_to_json.py
    af_records = [
        "04015", "04043", "04048", "04126", "04746", "04908", "04936", 
        "05091", "05121", "05261", "06426", "06453", "06997", "07162", 
        "07859", "07879", "08215", "08219", "08378", "08405", "08434", "08455"
    ]
    
    print(f"Downloading {len(af_records)} AFDB records to {af_dir}...")
    for rec in af_records:
        try:
            if not (af_dir / f"{rec}.hea").exists():
                wfdb.dl_database("afdb", str(af_dir), records=[rec])
                print(f"  + Downloaded AFDB {rec}")
        except Exception as e:
            print(f"  - Failed AFDB {rec}: {e}")
    print("[SUCCESS] AFDB download process finished.")

if __name__ == "__main__":
    download_data()
