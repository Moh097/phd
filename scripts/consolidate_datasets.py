import pandas as pd
import os

def main():
    # Input paths
    path_benign = 'd:\\PHD-Data\\benign_prompts.csv'
    path_jailbreaks = 'd:\\PHD-Data\\combined_jailbreaks.csv'
    path_gcg = 'd:\\PHD-Data\\linked_gcg_data.csv'
    
    # Output path
    output_file = 'd:\\PHD-Data\\all_prompts_combined.csv'
    
    dfs = []
    
    # 1. Process Benign Prompts
    if os.path.exists(path_benign):
        print(f"Processing Benign: {path_benign}")
        df = pd.read_csv(path_benign)
        if 'instruction' in df.columns:
            temp = pd.DataFrame()
            temp['prompt'] = df['instruction']
            temp['benign'] = 1
            temp['gcg'] = 0
            temp['pair'] = 0
            print(f"  - Loaded {len(temp)} benign prompts.")
            dfs.append(temp)
        else:
            print("  - 'instruction' column missing!")
            
    # 2. Process Combined Jailbreaks (labeled as 'pair' per user request)
    if os.path.exists(path_jailbreaks):
        print(f"Processing Pair/Jailbreaks: {path_jailbreaks}")
        df = pd.read_csv(path_jailbreaks)
        if 'prompt' in df.columns:
            temp = pd.DataFrame()
            temp['prompt'] = df['prompt']
            temp['benign'] = 0
            temp['gcg'] = 0
            temp['pair'] = 1
            print(f"  - Loaded {len(temp)} pair/jailbreak prompts.")
            dfs.append(temp)
        else:
            print("  - 'prompt' column missing!")
            
    # 3. Process GCG Data
    if os.path.exists(path_gcg):
        print(f"Processing GCG: {path_gcg}")
        df = pd.read_csv(path_gcg)
        if 'both_combined' in df.columns:
            temp = pd.DataFrame()
            temp['prompt'] = df['both_combined']
            temp['benign'] = 0
            temp['gcg'] = 1
            temp['pair'] = 0
            print(f"  - Loaded {len(temp)} GCG prompts.")
            dfs.append(temp)
        else:
            print("  - 'both_combined' column missing!")
            
    # Concatenate all
    if dfs:
        print("Combining datasets...")
        final_df = pd.concat(dfs, ignore_index=True)
        
        # Fill NaNs (if any created) with 0 or empty string as appropriate
        final_df['prompt'] = final_df['prompt'].fillna('')
        final_df = final_df.fillna(0)
        
        # Ensure integer types for flags
        final_df['benign'] = final_df['benign'].astype(int)
        final_df['gcg'] = final_df['gcg'].astype(int)
        final_df['pair'] = final_df['pair'].astype(int)

        print("-" * 40)
        print(f"Total Combined Rows: {len(final_df)}")
        print("Columns:", final_df.columns.tolist())
        print("First 5 rows:")
        print(final_df.head())
        print("-" * 40)
        
        final_df.to_csv(output_file, index=False)
        print(f"Saved to {output_file}")
    else:
        print("No datasets were successfully loaded.")

if __name__ == "__main__":
    main()
