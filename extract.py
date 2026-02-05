import requests
import pandas as pd
from bs4 import BeautifulSoup
from config import URL, TABLE_ATTRIBS

def extract():
    try:
        page = requests.get(URL, timeout=10).text
        soup = BeautifulSoup(page, 'html.parser')

        df = pd.DataFrame(columns=TABLE_ATTRIBS)
        tables = soup.find_all('tbody')
        rows = tables[2].find_all('tr')

        for row in rows:
            col = row.find_all('td')
            if len(col) != 0:
                if col[0].find('a') and '—' not in col[2].text:
                    data_dict = {
                        "Country": col[0].a.text.strip(),
                        "GDP_USD_millions": col[2].text.strip()
                    }
                    df = pd.concat([df, pd.DataFrame([data_dict])], ignore_index=True)

        return df

    except Exception as e:
        raise Exception(f"Extraction failed: {e}")
