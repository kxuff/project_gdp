from extract import extract
from transform import transform
from validate import validate_data
from load import load_to_db
from utils import log_progress
from config import *

def run_pipeline():
    try:
        log_progress("Pipeline started")

        df = extract()
        df.to_csv(RAW_CSV_PATH, index=False)
        log_progress("Extraction complete")

        df = transform(df)
        validate_data(df)
        df.to_csv(PROCESSED_CSV_PATH, index=False)
        log_progress("Transformation & validation complete")

        load_to_db(df, DB_NAME, TABLE_NAME)
        log_progress("Data loaded into DB")

        log_progress("Pipeline finished successfully")

    except Exception as e:
        log_progress(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()
