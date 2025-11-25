# check_files.py
for file in ["ground_truth.txt", "output_text.md"]:
    print(f"\n--- Checking {file} ---")
    try:
        with open(file, "r", encoding="utf-8") as f:
            content = f.read().strip()
            print("Characters:", len(content))
            print("Preview:", content[:300] + "..." if len(content) > 300 else content)
    except FileNotFoundError:
        print("❌ File not found!")
