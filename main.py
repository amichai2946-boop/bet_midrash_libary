import bet_midrash_helper as bet

from bidi.algorithm import get_display

SERVICE_ACCOUNT_FILE = 'creds.json'



SCOPES = ['https://www.googleapis.com/auth/spreadsheets']


service = bet.creat_server(SERVICE_ACCOUNT_FILE, SCOPES)
SPREADSHEET_ID = '1q2QbK1Ju-6lscBXRuv7rQq1TaWaNrF8TQg0QqeT679A'

RANGE_NAME = 'Sheet1!A2:B84' 


def main():
    #read the data of file (SPREADSHEET_ID) from RANGE_NAME
    result = service.spreadsheets().values().get(
    spreadsheetId=SPREADSHEET_ID, range=RANGE_NAME).execute()

    rows = result.get('values', [])
    print(f"Finde {len(rows)} lins:")
    for boke_name, category in rows:
        formatted_text = get_display("ספר: " + str(boke_name) + ", קטגוריה : " + str(category))
        print(formatted_text)

if __name__ == "__main__":
    main()