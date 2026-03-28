from aiogram.utils.keyboard import InlineKeyboardBuilder , ReplyKeyboardBuilder
from aiogram.filters.callback_data import CallbackData
from data import get_films

class FilmCallbackData(CallbackData,prefix= 'film',sep=';'):
    id: int
    name : str 

def films_keyboard_markup(films_list:list[dict]):
    builder = InlineKeyboardBuilder()
    builder.adjust(1,repeat=True)
    for id_film, info_film in enumerate(films_list):
        callbackdata = FilmCallbackData(id=id_film, **info_film)
        builder.button(text= info_film['name'], callback_data= callbackdata)
    builder.adjust(1,repeat=True)
    return builder.as_markup()


genres = ["action", "sci-fi", "drama", "historical", "war", "crime", "thriller", "comedy", "psych. thriller", "mystery", "horror", "psyc. drama", "adventure", "fantasy", "animation"]

def filter_genre_markup():
    builder = ReplyKeyboardBuilder()
    for id ,genre in enumerate(genres):
        builder.button(text= genre)
    return builder.as_markup()
