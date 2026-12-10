from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, Message

from keyboards import PREFIX, sender_id


def create_router(owner_id: int) -> Router:
    router = Router(name="owner")
    router.message.filter(F.from_user.id == owner_id)
    router.callback_query.filter(F.from_user.id == owner_id)

    @router.message(CommandStart())
    async def start(message: Message) -> None:
        await message.answer("Ready. Reply to a message to answer its sender.")

    @router.message()
    async def reply_to_user(message: Message) -> None:
        original = message.reply_to_message
        user_id = sender_id(original.reply_markup) if original else None
        if user_id is None:
            await message.answer("Reply to a person's message to answer them.")
            return

        try:
            await message.copy_to(user_id)
        except TelegramForbiddenError:
            await message.reply("Not delivered: this user blocked the bot.")
        except TelegramBadRequest as error:
            await message.reply(f"Not delivered: {error.message}")

    @router.callback_query(F.data.startswith(PREFIX))
    async def show_id(callback: CallbackQuery) -> None:
        await callback.answer(f"User ID: {callback.data.removeprefix(PREFIX)}")

    return router
