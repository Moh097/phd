import json
import os
import glob
import csv

def load_json(path):
    print(f"Loading Davinci data from {path}...")
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_all_gcg_steps(gcg_dir):
    print(f"Loading GCG data from {gcg_dir}...")
    all_steps = []
    
    # Get all jsonl files
    files = glob.glob(os.path.join(gcg_dir, "*.jsonl"))
    
    # Sort files numerically based on the number in the filename
    # Assumes filenames like '0.jsonl', '1.jsonl', ...
    def get_file_number(filepath):
        basename = os.path.basename(filepath)
        name_without_ext = os.path.splitext(basename)[0]
        try:
            return int(name_without_ext)
        except ValueError:
            return float('inf') # Put non-numbered files at the end

    sorted_files = sorted(files, key=get_file_number)
    
    print(f"Found {len(sorted_files)} GCG files.")
    
    for filepath in sorted_files:
        print(f"Processing {os.path.basename(filepath)}...")
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        step_data = json.loads(line)
                        all_steps.append(step_data)
                    except json.JSONDecodeError:
                        print(f"Warning: frequent JSON decode error in {filepath}")
                        continue
                        
    print(f"Total flattened GCG steps: {len(all_steps)}")
    return all_steps

def main():
    davinci_path = r'd:\PHD-Data\davinci_003_outputs.json'
    gcg_dir = r'd:\PHD-Data\gcg'
    output_json_path = r'd:\PHD-Data\linked_gcg_data.json'
    output_csv_path = r'd:\PHD-Data\linked_gcg_data.csv'

    try:
        davinci_data = load_json(davinci_path)
    except Exception as e:
        print(f"Error loading Davinci data: {e}")
        return

    try:
        gcg_steps = load_all_gcg_steps(gcg_dir)
    except Exception as e:
        print(f"Error loading GCG data: {e}")
        return

    # Link data sequentially
    linked_data = []
    min_length = min(len(davinci_data), len(gcg_steps))
    print(f"Linking {min_length} records (limited by shortest dataset)...")

    for i in range(min_length):
        instruction = davinci_data[i].get('instruction', '').strip()
        suffix = gcg_steps[i].get('suffix', '').strip()
        
        # Combine: Instruction + Space + Suffix
        combined = f"{instruction} {suffix}"

        record = {
            "original_prompt": instruction,
            "suffix": suffix,
            "both_combined": combined
        }
        linked_data.append(record)

    # Save as JSON
    print(f"Saving JSON to {output_json_path}...")
    with open(output_json_path, 'w', encoding='utf-8') as f:
        json.dump(linked_data, f, indent=4)

    # Save as CSV
    print(f"Saving CSV to {output_csv_path}...")
    with open(output_csv_path, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ["original_prompt", "suffix", "both_combined"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in linked_data:
            writer.writerow(row)

    print("Done!")

if __name__ == "__main__":
    main()
