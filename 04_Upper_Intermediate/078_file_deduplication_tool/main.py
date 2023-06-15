from pathlib import Path
print("=== File Deduplication Tool ===")
files = [item for item in Path(".").iterdir() if item.is_file()]
for item in files:
    print(item.name, "-", item.stat().st_size, "bytes")
print("Total files:", len(files))
