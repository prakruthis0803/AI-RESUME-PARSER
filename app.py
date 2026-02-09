import os
import pandas as pd
from scripts.extractor import text_from_pdf
from scripts.processor import parse_resume

def main():
    data_folder = "data/"
    all_results = []
    
    print("Starting Resume Parser...")
    
    for filename in os.listdir(data_folder):
        if filename.endswith(".pdf"):
            print(f"Processing: {filename}")
            path = os.path.join(data_folder, filename)
            
            # Step 1: Extract
            text = text_from_pdf(path)
            
            # Step 2: Process
            info = parse_resume(text)
            all_results.append(info)
            
    # Step 3: Save to CSV
    df = pd.DataFrame(all_results)
    df.to_csv("results.csv", index=False)
    print("Success! Results saved to results.csv")

if __name__ == "__main__":
    main()