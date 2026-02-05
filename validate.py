def validate_data(df):
    assert df.isnull().sum().sum() == 0, "Null values found!"
    assert (df["GDP_USD_billions"] > 0).all(), "GDP must be positive!"
    assert df["Country"].is_unique, "Duplicate countries detected!"
