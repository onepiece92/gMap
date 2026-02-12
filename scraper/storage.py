import pandas as pd
import os

class Storage:
    def save_to_csv(self, data, filename="results.csv"):
        # Create gmap directory if it doesn't exist
        output_dir = "gmap"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        # Update filename to include the directory
        filepath = os.path.join(output_dir, filename)
        
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False)
        print(f"Saved {len(data)} records to {filepath}")
