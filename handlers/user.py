from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards import sender_keyboard


def create_router(owner_id: int) -> Router:
    router = Router(name="user")
    router.message.filter(F.chat.type == "private")

    @router.message(CommandStart())
    async def start(message: Message) -> None:
        await message.answer("Hi! Send your message here and I'll get it.")

    @router.message()
    async def to_owner(message: Message, bot: Bot) -> None:
        try:
            await bot.copy_message(
                chat_id=owner_id,
                from_chat_id=message.chat.id,
                message_id=message.message_id,
                reply_markup=sender_keyboard(message.from_user),
            )
        except TelegramBadRequest:
            await message.answer("Sorry, I can't deliver this type of message.")

    return router
