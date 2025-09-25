"""
Download Flight Status Prediction Dataset from Kaggle
"""

import os
import kagglehub

def download_flight_dataset():
    """Download the flight delay dataset from Kaggle"""
    print("Downloading Flight Delay Dataset from Kaggle...")
    
    # Download dataset
    path = kagglehub.dataset_download("robikscube/flight-delay-dataset-20182022")
    
    print(f"Dataset downloaded to: {path}")
    
    # List downloaded files
    print("\nDownloaded files:")
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path) / (1024**2)  # Convert to MB
            print(f"- {file} ({file_size:.2f} MB)")
    
    return path

if __name__ == "__main__":
    dataset_path = download_flight_dataset()
    print(f"\nDataset is ready at: {dataset_path}") 