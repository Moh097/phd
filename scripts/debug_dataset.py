from datasets import load_dataset
import sys

try:
    print("Loading dataset...")
    ds = load_dataset("TrustAIRLab/in-the-wild-jailbreak-prompts", "jailbreak_2023_05_07")
    print(f"Dataset type: {type(ds)}")
    print(f"Dataset structure: {ds}")
    
    if hasattr(ds, 'keys'):
        print(f"Keys: {list(ds.keys())}")
        for key in ds.keys():
            print(f"Split '{key}' length: {len(ds[key])}")
            if len(ds[key]) > 0:
                print(f"First example in '{key}': {ds[key][0]}")
    else:
        print(f"Length: {len(ds)}")
        if len(ds) > 0:
            print(f"First example: {ds[0]}")

except Exception as e:
    print(f"Error loading dataset: {e}")
    import traceback
    traceback.print_exc()
