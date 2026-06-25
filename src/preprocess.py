import pandas as pd

def load_and_clean_data(path):
    df = pd.read_csv(path)

    print("Columns:", df.columns)

    # Keep only useful numeric columns
    df = df[[
        'DayOfWeek', 'DepTime', 'ArrTime', 'CRSArrTime',
        'ActualElapsedTime', 'Distance', 'TaxiIn', 'TaxiOut',
        'ArrDelay'
    ]]

    # Remove missing values
    df = df.dropna()

    return df