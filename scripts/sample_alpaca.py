import pandas as pd
import json
import random

def main():
    input_file = 'alpaca_data.json'
    output_file = 'benign_prompts.csv'
    sample_size = 900
    
    print(f"Loading data from {input_file}...")
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        print(f"Total records found: {len(data)}")
        
        if len(data) < sample_size:
            print(f"Warning: Only {len(data)} records available. Sampling all of them.")
            sample_size = len(data)
            
        print(f"Sampling {sample_size} records...")
        sampled_data = random.sample(data, sample_size)
        
        df = pd.DataFrame(sampled_data)
        
        print("First 5 rows of sampled data:")
        print(df.head())
        
        df.to_csv(output_file, index=False)
        print(f"\nSuccessfully saved {sample_size} prompts to {output_file}")
        
    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
