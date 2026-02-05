URL = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"

DB_NAME = "World_Economies.db"
TABLE_NAME = "Countries_by_GDP"

RAW_CSV_PATH = "data/raw/gdp_raw.csv"
PROCESSED_CSV_PATH = "data/processed/gdp_cleaned.csv"

LOG_PATH = "logs/etl_log.txt"

TABLE_ATTRIBS = ['Country', 'GDP_USD_millions']