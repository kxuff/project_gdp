from datetime import datetime
from config import LOG_PATH

def log_progress(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_PATH, "a") as f:
        f.write(f"{timestamp} : {message}\n")
