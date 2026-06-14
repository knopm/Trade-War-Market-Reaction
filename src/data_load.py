import os
import zipfile
from pathlib import Path

def download_and_extract_data(data_dir="data/raw"):
    """
    Downloads the trade war dataset from Kaggle and extracts it.
    Skips the download step if required files are already present locally.
    """
    data_path = Path(data_dir)
    
    required_files = [
        "market_reaction.csv", 
        "trade_balance.csv", 
        "tariff_rates.csv", 
        "tariff_news_headlines.csv"
    ]
    
    # Skip download if all required source files exist
    if data_path.exists() and all((data_path / f).exists() for f in required_files):
        print("Data files found locally. Skipping download step.")
        return

    # Ensure target directory structure exists
    data_path.mkdir(parents=True, exist_ok=True)
    zip_path = data_path / "us-tariff-and-trade-war-impact-dataset-2018-present.zip"
    
    print("Connecting to the Kaggle API...")
    
    try:
        # Import placed locally to avoid initialization crashes if credentials are unset
        import kaggle
        
        kaggle.api.dataset_download_files(
            "belbino/us-tariff-and-trade-war-impact-dataset-2018-present", 
            path=str(data_path), 
            unzip=False
        )
        
        print(f"Extracting source files to {data_path}...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(data_path)
            
        # Clean up temporary zip archive
        zip_path.unlink()
        print("Data ingestion and extraction complete.")
        
    except Exception as e:
        print("\n" + "!" * 60)
        print("KAGGLE API ERROR: Dataset download failed.")
        print("Verify that 'kaggle.json' is correctly placed in the ~/.kaggle/ directory.")
        print(f"Details: {e}")
        print("!" * 60 + "\n")
        raise e