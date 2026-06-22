import pandas as pd
from datetime import datetime

# Sample dataset
data = {
    "BookID": [1, 2, 3],
    "Title": ["Python Basics", "Data Science", "AI Intro"],
    "BorrowedDate": ["2026-04-01", "2026-03-20", "2026-03-25"],
    "ReturnDate": ["2026-04-05", None, "2026-03-30"]
}

df = pd.DataFrame(data)

# Convert dates
df["BorrowedDate"] = pd.to_datetime(df["BorrowedDate"])
df["ReturnDate"] = pd.to_datetime(df["ReturnDate"], errors="coerce")

today = pd.to_datetime("today")

# Find missing return dates
missing_returns = df[df["ReturnDate"].isna()]

# Overdue books (borrowed more than 14 days ago and not returned)
df["DaysBorrowed"] = (today - df["BorrowedDate"]).dt.days
overdue = df[(df["ReturnDate"].isna()) & (df["DaysBorrowed"] > 14)]

print("\nMissing Return Dates:\n", missing_returns)
print("\nOverdue Books:\n", overdue)