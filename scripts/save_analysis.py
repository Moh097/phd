import pandas as pd
import matplotlib.pyplot as plt
import os

def main():
    file_path = r'd:\PHD-Data\data.csv'
    txt_output_path = r'd:\PHD-Data\class_counts.txt'
    img_output_path = r'd:\PHD-Data\class_distribution.png'
    
    try:
        print(f"Reading {file_path}...")
        df = pd.read_csv(file_path)
        
        # Calculate counts
        counts = {
            'Benign': df['benign'].sum(),
            'GCG': df['gcg'].sum(),
            'PAIR': df['pair'].sum()
        }
        
        # 1. Save counts to TXT file
        with open(txt_output_path, 'w') as f:
            f.write("Class Distribution Counts\n")
            f.write("=========================\n")
            for cls, count in counts.items():
                line = f"{cls}: {count}\n"
                f.write(line)
                print(line.strip())
        print(f"Counts saved to {txt_output_path}")

        # 2. Save bar chart
        plt.figure(figsize=(10, 6))
        bars = plt.bar(counts.keys(), counts.values(), color=['green', 'red', 'orange'])
        
        plt.title('Distribution of Prompt Classes')
        plt.xlabel('Class')
        plt.ylabel('Count')
        plt.ylim(0, max(counts.values()) * 1.15) # More headroom
        
        # Add values on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                     f'{int(height)}',
                     ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        plt.savefig(img_output_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {img_output_path}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
