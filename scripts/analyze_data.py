import pandas as pd
import matplotlib.pyplot as plt

def main():
    file_path = 'd:\\PHD-Data\\data.csv'
    
    try:
        df = pd.read_csv(file_path)
        
        # Calculate counts for each class column
        counts = {
            'Benign': df['benign'].sum(),
            'GCG': df['gcg'].sum(),
            'PAIR': df['pair'].sum()
        }
        
        print("Class Counts:")
        for cls, count in counts.items():
            print(f"{cls}: {count}")
            
        # Create bar chart
        plt.figure(figsize=(8, 6))
        plt.bar(counts.keys(), counts.values(), color=['green', 'red', 'orange'])
        plt.title('Distribution of Prompt Classes')
        plt.xlabel('Class')
        plt.ylabel('Count')
        
        # Add text labels on the bars
        for i, (cls, count) in enumerate(counts.items()):
            plt.text(i, count, str(count), ha='center', va='bottom')
            
        # In a notebook, use plt.show()
        # For this script, we'll confirm it ran by just printing.
        print("\nPlot generation logic is ready.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
