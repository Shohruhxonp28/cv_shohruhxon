import requests
import gspread
from google.oauth2.service_account import Credentials
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

def send_telegram_message(name, email, phone, message):
    if not settings.TELEGRAM_BOT_TOKEN or not settings.TELEGRAM_CHAT_ID:
        logger.warning("Telegram token or chat ID is missing. Notification not sent.")
        return False
        
    text = (
        f"<b>New Contact Message</b>\n\n"
        f"<b>Name:</b> {name}\n"
        f"<b>Email:</b> {email}\n"
        f"<b>Phone:</b> {phone}\n"
        f"<b>Message:</b>\n{message}"
    )
        
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': settings.TELEGRAM_CHAT_ID,
        'text': text,
        'parse_mode': 'HTML'
    }
    
    try:
        response = requests.post(url, data=payload, timeout=10)
        response.raise_for_status()
        return True
    except Exception as e:
        logger.error(f"Error sending Telegram message: {e}")
        return False

def append_to_google_sheet(name, email, phone, message, created_at):
    if not settings.GOOGLE_SHEETS_CREDENTIALS_FILE or not settings.GOOGLE_SHEET_ID:
        logger.warning("Google Sheets credentials or Sheet ID missing. Row not appended.")
        return False
        
    scopes = [
        'https://www.googleapis.com/auth/spreadsheets',
        'https://www.googleapis.com/auth/drive'
    ]
    
    try:
        credentials = Credentials.from_service_account_file(
            settings.GOOGLE_SHEETS_CREDENTIALS_FILE,
            scopes=scopes
        )
        
        client = gspread.authorize(credentials)
        sheet = client.open_by_key(settings.GOOGLE_SHEET_ID).sheet1
        
        row_data = [str(created_at), name, email, phone, message]
        sheet.append_row(row_data)
        return True
    except Exception as e:
        logger.error(f"Error appending to Google Sheet: {e}")
        return False
