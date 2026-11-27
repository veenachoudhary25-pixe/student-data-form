
import gspread
import os

def send_to_sheet(record):

    credentials_file = os.getenv(
        "GOOGLE_SERVICE_ACCOUNT_FILE",
        "service_account.json"
    )

    gc = gspread.service_account(
        filename=credentials_file
    )

    spreadsheet = gc.open("Data Storeg")
    worksheet = spreadsheet.sheet1

    headers = [
        "User Name",
        "Age",
        "Cohort",
        "Phase",
        "Help is needed."
    ]

    if not worksheet.get_all_values():
        worksheet.append_row(headers)

    values = [record[key] for key in headers]

    worksheet.append_row(
        values,
        value_input_option="USER_ENTERED"
    )

    print("Data successfully saved to Google Sheets!")
