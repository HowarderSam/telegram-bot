from aiogram.filters import Command 
from aiogram.types.bot_command import BotCommand

FILMS_COMMAND = Command('films')
START_COMMAND = Command('start')
HELP_COMMAND = Command('help')
SEARCH_COMMAND = Command('search')
FILTER_COMMAND = Command('filter')


FILMS_BOT_COMMAND = BotCommand(command='films', description="Перегляд списку фільмів")
START_BOT_COMMAND = BotCommand(command= 'start', description='Почати розмову')
HELP_BOT_COMMAND = BotCommand(command='help', description=' Всі команди' )
SEARCH_BOT_COMMAND = BotCommand(command='search',description='Пошук фільмів')
FILTER_BOT_COMMAND   = BotCommand(command='filter',description='Фільрувати фільми')
