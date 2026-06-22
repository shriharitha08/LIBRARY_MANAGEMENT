import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()  # remove hidden spaces
    return df


def clean_missing_return_dates(df):
    df['return_date'] = df['return_date'].fillna("Not Returned")
    return df


def convert_dates(df):
    df['issue_date'] = pd.to_datetime(df['issue_date'])
    df['return_date'] = pd.to_datetime(df['return_date'], errors='coerce')
    return df


def find_overdue_books(df):
    today = pd.to_datetime("today")

    df['expected_return'] = df['issue_date'] + pd.to_timedelta(df['due_days'], unit='D')

    df['overdue'] = df.apply(
        lambda row: pd.isna(row['return_date']) and today > row['expected_return'],
        axis=1
    )

    return df