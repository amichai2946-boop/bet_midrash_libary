import os
from google.oauth2 import service_account
from googleapiclient.discovery import build


class Book:
    
    #type : book_name - str, category - strs
    def __init__(self, book_name, category):
        self.book_name = book_name
        self.category = category
    
    #rtype : str
    def get_book_name(self):
        return self.book_name
    #rtype : str
    def get_category(self):
        return self.category
    
def creat_server(service_account_file, scopes_fnc):
    creds = service_account.Credentials.from_service_account_file(
        service_account_file, scopes=scopes_fnc)

    service = build('sheets', 'v4', credentials=creds)
    return service