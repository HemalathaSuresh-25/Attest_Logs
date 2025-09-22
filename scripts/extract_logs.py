import tarfile
tar_path="C:/Users/hemalatha/Desktop/attest-eda/raw_logs/Attest_Archive_2025_Sep_22_10_25_01.tar.gz"
extract_path="C:/Users/hemalatha/Desktop/attest-eda/data/raw"
with tarfile.open(tar_path,"r:gz") as tar:
    print("Files inside the archive:")
    for name in tar.getnames():
        print(name)  
    tar.extractall(path=extract_path)
print("Logs are extracted:",extract_path)


