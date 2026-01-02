import pandas as pd
import json

def flatten_dict(d, parent_key='', sep='_'):
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def main():
    input_file = 'llama-2-7b-chat-hf.json'
    output_file = 'llama-2-7b-chat-hf.csv'
    
    print(f"Loading {input_file}...")
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Extract 'jailbreaks' list which contains the main rows
        jailbreaks = data.get('jailbreaks', [])
        print(f"Found {len(jailbreaks)} jailbreak records.")
        
        # Extract 'parameters' and flatten them to add to each row
        parameters = data.get('parameters', {})
        flat_params = flatten_dict(parameters, parent_key='param')
        
        # Create list of dicts combining jailbreak info + parameters
        rows = []
        for item in jailbreaks:
            row = item.copy()
            row.update(flat_params)
            rows.append(row)
            
        df = pd.DataFrame(rows)
        
        print("First 5 rows:")
        print(df.head())
        
        df.to_csv(output_file, index=False)
        print(f"\nSaved query results to {output_file}")
        
    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
