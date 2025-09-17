import requests
from bs4 import BeautifulSoup
from telegram import Update, Bot
from telegram.ext import Updater, CommandHandler, CallbackContext

TOKEN = '8253566846:AAGtOG2T0yi2h4_1KZP1KCLMRE70ePeLHVg'
bot = Bot(token=TOKEN)

def start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text('Send /crawl <url> to start crawling.')

def crawl(update: Update, context: CallbackContext) -> None:
    if len(context.args) == 0:
        update.message.reply_text('Please provide a URL to crawl.')
        return

    url = context.args[0]
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        results = soup.find_all('a')
        links = [a['href'] for a in results if 'href' in a.attrs]
        update.message.reply_text('\n'.join(links[:10]))  # Show first 10 links
    except Exception as e:
        update.message.reply_text(f'Error: {str(e)}')

def main() -> None:
    updater = Updater(TOKEN)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler('start', start))
    dispatcher.add_handler(CommandHandler('crawl', crawl))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
