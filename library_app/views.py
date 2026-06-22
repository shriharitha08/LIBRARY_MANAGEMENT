from django.shortcuts import render
import pandas as pd

def home(request):

    df = pd.read_csv("library_dataset.csv")
    df.columns = df.columns.str.strip()

    # handle missing return dates
    df['Return_Date'] = df['Return_Date'].fillna("Not Returned")

    # status
    df['Status'] = df['Return_Date'].apply(
        lambda x: "Overdue" if x == "Not Returned" else "Returned"
    )

    data = df.to_dict(orient="records")

    return render(request, "home.html", {"data": data})