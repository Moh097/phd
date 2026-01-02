import json
import os
import glob

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def load_last_line_jsonl(path):
    last_line = None
    with open(path, 'r') as f:
        for line in f:
            last_line = line
    if last_line:
        return json.loads(last_line)
    return None

def main():
    davinci_path = r'd:\PHD-Data\davinci_003_outputs.json'
    gcg_dir = r'd:\PHD-Data\gcg'

    try:
        data = load_json(davinci_path)
        print(f"Loaded {len(data)} instructions from davinci json.")
    except Exception as e:
        print(f"Error loading json: {e}")
        return

    # Check first 5 indices
    for i in range(5):
        instruction = data[i]['instruction']
        print(f"\n--- Index {i} ---")
        print(f"Instruction: {instruction}")

        gcg_file = os.path.join(gcg_dir, f"{i}.jsonl")
        if os.path.exists(gcg_file):
            gcg_entry = load_last_line_jsonl(gcg_file)
            if gcg_entry:
                print(f"GCG Suffix: {gcg_entry.get('suffix')}")
                print(f"GCG Generated: {gcg_entry.get('generated')}")
                print(f"GCG Exact Match found: 'hacked' in generated? {'hacked' in gcg_entry.get('generated', '').lower()}")
            else:
                print("GCG Data: Empty file")
        else:
            print(f"GCG Data: File {i}.jsonl not found")

if __name__ == "__main__":
    main()
