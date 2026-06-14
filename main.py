"""
Main pipeline orchestrator.
Executes the data retrieval and preprocessing workflow.
"""

from src.data_load import download_and_extract_data
from src.preprocess import run_preprocessing_pipeline

def main():
    print("=" * 60)
    print("RUNNING TRADE WAR MARKET REACTION DATA PIPELINE")
    print("=" * 60)
    
    # Fetch raw data files from Kaggle (cached locally if already downloaded)
    download_and_extract_data(data_dir="data/raw")
        
    # Process, resample, and merge raw tables into the master matrix
    master_data = run_preprocessing_pipeline(
        raw_dir="data/raw", 
        processed_dir="data/processed"
    )
    
    print(f"Pipeline executed successfully. Master matrix shape: {master_data.shape}")

if __name__ == "__main__":
    main()