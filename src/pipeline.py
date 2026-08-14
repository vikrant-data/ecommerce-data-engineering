import sys
from pathlib import Path

# Project root ko Python path me add karo
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

# Modules import karo
from extract.extract_data import extract_data
from transform.transform_data import transform_data
from load.load_data import load_data
from tests.data_quality import run_quality_checks
from utils.logger import get_logger

logger = get_logger()
def run_pipeline():
    logger.info("E-Commerce ETL Pipeline Started")
    

    try:

        # 1. EXTRACT
        logger.info("\n[1/4] Extracting data...")
        extract_data()
        logger.info(" Extraction completed.")

        # 2. TRANSFORM
        logger.info("\n[2/4] Transforming data...")
        customers, products, orders = transform_data()
        logger.info(" Transformation completed.")

        # 3. LOAD
        logger.info("\n[3/4] Loading data...")
        load_data(customers, products, orders)
        logger.info(" Loading completed.")

        # 4. DATA QUALITY
        logger.info("\n[4/4] Running Data Quality Checks...")
        run_quality_checks()
        logger.info(" Data quality checks completed.")

        logger.info("\n E-Commerce ETL Pipeline Completed Successfully!")

    except Exception as e:
        logger.info(f"\n Pipeline failed with error: {e}")


if __name__ == "__main__":
    run_pipeline()