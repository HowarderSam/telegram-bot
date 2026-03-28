import asyncio
import logging
import sys
from secret import TOKEN
from aiogram import Bot, Dispatcher, F, html 
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message , CallbackQuery ,URLInputFile , ReplyKeyboardRemove
from data import get_films,add_film
from keyboards import films_keyboard_markup , FilmCallbackData,filter_genre_markup
from commands import BotCommand, HELP_BOT_COMMAND, START_BOT_COMMAND, FILMS_BOT_COMMAND,SEARCH_BOT_COMMAND,FILTER_BOT_COMMAND
from models import Film
from bot_state import FilmState , MovieStates
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State ,StatesGroup


ADMIN_ID = 1448066271



dp = Dispatcher()



@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Привіт, {html.bold(message.from_user.full_name)}я був створен щоб допомогти вам вибрати фільм на вечір!.")
    user = message.from_user
    await message.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"New user:\nUsername: @{user.username or 'No username'}\nUser ID: {user.id}"
    )



@dp.message(Command('help'))
async def command_help_handler(message: Message) -> None:
    await message.answer(f'/start - щоб запустити бота.\n/help - Подивитись всі команди')



@dp.message(Command('films'))
async def command_films_handler(message: Message, ) -> None:
    films = get_films()
    keyboard = films_keyboard_markup(films)
    await message.answer(f"Список популярних фільмів:", reply_markup=keyboard)


@dp.message(Command('search'))
async def command_search_handler(message: Message,state:FSMContext) -> None:
    await message.answer("Введіть назву фільму для пошуку:")
    await state.set_state(MovieStates.search_query)


@dp.message(MovieStates.search_query)
async def get_search_query(message: Message, state:FSMContext) -> None:
    query = message.text.lower()
    films = get_films()
    results = [film for film in films if query in film['name'].lower()]

    if results:
        for film in results:
            await message.answer(f"Знайдено: {film['name']} - {film['description']}")
    else:
        await message.answer("Фільм не знайдено.")
    
    await state.clear()






@dp.message(Command('filter'))
async def command_search_handler(message: Message,state:FSMContext) -> None:
    await message.answer("Введіть жанр для пошуку:",reply_markup=filter_genre_markup())
    await state.set_state(MovieStates.filter_criteria)


@dp.message(MovieStates.filter_criteria)
async def get_search_query(message: Message, state:FSMContext) -> None:
    query = message.text.lower()
    films = get_films()
    results = [film for film in films if query in film['genre'].lower()]

    if results:
        for film in results:
            await message.answer(f"Знайдено: {film['name']} - {film['description']}",reply_markup= ReplyKeyboardRemove())
    else:
        await message.answer("Фільм не знайдено.")
    
    await state.clear()











@dp.callback_query(FilmCallbackData.filter())
async def callback_film(callback: CallbackQuery,callback_data:FilmCallbackData) -> None:
    film_info = get_films(film_id=callback_data.id)
    new_film = Film(**film_info)

    text = f"{html.bold('Фільм:')} {new_film.name}\n" \
           f"{html.bold('Опис:')} {new_film.description}\n" \
           f"{html.bold('Рейтинг:')} {new_film.rating}\n" \
           f"{html.bold('Жанр:')} {new_film.genre}\n" \
           f"{html.bold('Актори:')} {', '.join(new_film.actors)}\n"

    await callback.message.answer_photo(caption=text,
                                        photo=URLInputFile(new_film.poster))
   

@dp.message(Command('create_film')) 
@dp.message(Command('add_film'))
async def command_create_films_handler(message: Message, state:FSMContext) -> None:
    await state.set_state(FilmState.name)
    await message.answer('Введіть назву фільму: ')


# def back(text,state,new_state, message):
#     if message.text.lower() == "назад":
#         state.set_state(FilmState.new_state)  
#         message.answer("Повертаємось назад...")
#         return True
    # if back(message.text, state,FilmState.name,message):
    #     return
    # else:



@dp.message(FilmState.name)
async def film_name(message: Message, state:FSMContext) -> None:
    await state.update_data(name=message.text)
    await state.set_state(FilmState.description)
    await message.answer('Введіть опис фільму: ')


@dp.message(FilmState.description)
async def film_description(message: Message, state:FSMContext) -> None:
        await state.update_data(description=message.text)
        await state.set_state(FilmState.rating)
        await message.answer('Введіть рейтинг фільму: ')


@dp.message(FilmState.rating)
async def film_rating(message: Message, state:FSMContext) -> None:
    await state.update_data(rating=float(message.text))
    await state.set_state(FilmState.genre)
    await message.answer('Введіть жанр фільму: ')



@dp.message(FilmState.genre)
async def film_genre(message: Message, state:FSMContext) -> None:
    await state.update_data(genre=message.text)
    await state.set_state(FilmState.actors)
    await message.answer('Введіть акторів через ";": ')



@dp.message(FilmState.actors)
async def film_actors(message: Message, state:FSMContext) -> None:
    await state.update_data(actors =[i for i in  (message.text.split('; '))])
    await state.set_state(FilmState.poster)
    await message.answer('Введіть посилання на постер')


@dp.message(FilmState.poster)
async def film_poster(message: Message, state :FSMContext) -> None:
    data = await state.update_data(poster = message.text )
    film = Film(**data)
    add_film(film.model_dump())
    await state.clear()
    await message.answer("Фільм успішно доданий!")



@dp.message(F.text, flags={"allow_other_handlers": True})
async def forward_user_message(message: Message) -> None:
    if message.from_user.id != ADMIN_ID:
        user = message.from_user
        text = message.text or "<non-text message>"
        msg = f" Message from @{user.username or 'NoUsername'} ({user.id}):\n{text}"
        await message.bot.send_message(chat_id=ADMIN_ID, text=msg)











#split != join






























# https://docs.aiogram.dev/en/latest/dispatcher/finite_state_machine/

# @dp.message()
# async def echo_handler(message: Message) -> None:
#     try:
#         await message.send_copy(chat_id=message.chat.id)
#     except TypeError:
#         await message.answer("Nice try!")


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await bot.set_my_commands(
        [
            FILMS_BOT_COMMAND,
            START_BOT_COMMAND,
            HELP_BOT_COMMAND,
            SEARCH_BOT_COMMAND,
            FILTER_BOT_COMMAND
        ]
    )
    await dp.start_polling(bot)






if __name__ == "__main__":
    asyncio.run(main())