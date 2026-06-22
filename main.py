from utils import load_data, clean_missing_return_dates, convert_dates, find_overdue_books

# Load dataset
file_path = "library_dataset.csv"
df = load_data(file_path)

print("\n ORIGINAL DATA")
print(df)

# Clean missing return dates
df = clean_missing_return_dates(df)

# Convert date columns
df = convert_dates(df)

# Find overdue books
df = find_overdue_books(df)

print("\n PROCESSED DATA")
print(df)

# Show overdue books only
overdue_books = df[df['overdue'] == True]

print("\n OVERDUE BOOKS")
print(overdue_books)

# Save result
overdue_books.to_csv("output/overdue_books.csv", index=False)

print("\n DONE: Output saved in output folder")