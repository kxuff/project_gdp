import numpy as np

def transform(df):
    GDP_list = [float(x.replace(',', '')) for x in df["GDP_USD_millions"]]
    GDP_list = [np.round(x / 1000, 2) for x in GDP_list]

    df["GDP_USD_billions"] = GDP_list
    df.drop(columns=["GDP_USD_millions"], inplace=True)

    return df
