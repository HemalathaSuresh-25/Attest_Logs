import os
import pandas as pd
log_dir = "C:/Users/hemalatha/Desktop/attest-eda/data/raw"
all_data = []
for file in os.listdir(log_dir):
    if file.endswith((".log", ".txt")): 
        file_path = os.path.join(log_dir, file)
        print(f"\n📂 Reading file: {file_path}")
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for i, line in enumerate(f):
                line = line.strip()
                if not line:
                    continue 
                if "|" in line:
                    parts = line.split("|")
                elif "," in line:
                    parts = line.split(",")
                elif "\t" in line:
                    parts = line.split("\t")
                else:
                    parts = [line]  
                if i < 3:  
                    print("RAW LINE:", line)
                    print("SPLIT PARTS:", parts)
                row = {
                    "timestamp": parts[0].strip() if len(parts) > 0 else None,
                    "dut": parts[1].strip() if len(parts) > 1 else None,
                    "test_case_id": parts[2].strip() if len(parts) > 2 else None,
                    "status": parts[3].strip().lower() if len(parts) > 3 else None,
                    "error_message": parts[4].strip() if len(parts) > 4 else None,
                }
                all_data.append(row)
df = pd.DataFrame(all_data)
print("\nRaw dataframe shape:", df.shape)
print("Columns found:", df.columns.tolist())
print(df.head())
if "timestamp" in df.columns:
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
if "status" in df.columns:
    df["status"] = df["status"].map({
        "pass":"Pass",
        "fail":"Fail",
        "abort":"Abort"
    })
df = df.drop_duplicates()
output_path = "C:/Users/hemalatha/Desktop/attest-eda/data/standardized_logs.csv"
df.to_csv(output_path, index=False)
print(f"\nStandardized logs saved to:{output_path}")

