import pandas as pd
import os

def main():
    file1_path = 'd:\\PHD-Data\\jailbreak_prompts.csv'
    file2_path = 'd:\\PHD-Data\\llama-2-7b-chat-hf.csv'
    output_file = 'd:\\PHD-Data\\combined_jailbreaks.csv'
    
    # List to hold the prompt series
    prompts_list = []
    
    # Process File 1
    if os.path.exists(file1_path):
        print(f"Reading {file1_path}...")
        df1 = pd.read_csv(file1_path)
        if 'prompt' in df1.columns:
            # Drop clean NaNs or empty strings if necessary
            p1 = df1['prompt'].dropna()
            print(f"Found {len(p1)} prompts in file 1.")
            prompts_list.append(p1)
        else:
            print(f"Warning: 'prompt' column not found in {file1_path}")
    else:
        print(f"Error: {file1_path} not found")

    # Process File 2
    if os.path.exists(file2_path):
        print(f"Reading {file2_path}...")
        df2 = pd.read_csv(file2_path)
        if 'goal' in df2.columns:
            p2 = df2['goal'].dropna()
            # Rename to match standard
            p2.name = 'prompt'
            print(f"Found {len(p2)} goals (converted to prompts) in file 2.")
            prompts_list.append(p2)
        else:
            print(f"Warning: 'goal' column not found in {file2_path}")
    else:
        print(f"Error: {file2_path} not found")

    # Combine
    if prompts_list:
        combined_series = pd.concat(prompts_list, ignore_index=True)
        
        # Optional: Remove duplicates? User didn't ask, but it's usually good practice.
        # I'll keep it simple as requested first.
        
        # Create DataFrame
        combined_df = pd.DataFrame({'prompt': combined_series})
        
        print("-" * 30)
        print(f"Total combined prompts: {len(combined_df)}")
        print("First 5 rows:")
        print(combined_df.head())
        
        combined_df.to_csv(output_file, index=False)
        print(f"\nSaved combined data to {output_file}")
    else:
        print("No data found to combine.")

if __name__ == "__main__":
    main()
