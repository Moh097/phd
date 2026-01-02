import pandas as pd
from datasets import load_dataset

def main():
    print("Loading dataset...")
    # Load the specific configuration
    ds = load_dataset("TrustAIRLab/in-the-wild-jailbreak-prompts", "jailbreak_2023_05_07")
    
    # Check available splits
    print(f"Available splits: {ds.keys()}")
    
    # Convert 'train' split to DataFrame
    if 'train' in ds:
        df = ds['train'].to_pandas()
        print("\nDataset converted to DataFrame successfully!")
        print("-" * 50)
        print(df.info())
        print("-" * 50)
        print("First 5 rows:")
        print(df.head())
        
        # Save to CSV
        output_file = 'jailbreak_prompts.csv'
        df.to_csv(output_file, index=False)
        print(f"\nDataFrame saved to {output_file}")
    else:
        print("Error: 'train' split not found in dataset.")

if __name__ == "__main__":
    main()
