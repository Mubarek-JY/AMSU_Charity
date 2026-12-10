"""The sender's ID travels inside a button, so no database is needed."""
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, User

PREFIX = "u:"


def sender_keyboard(user: User) -> InlineKeyboardMarkup:
    account = f"@{user.username}" if user.username else "no username"
    # Must stay the first button: sender_id() reads it
    rows = [[InlineKeyboardButton(
        text=f"👤 {user.full_name} ({account})",
        callback_data=f"{PREFIX}{user.id}",
    )]]
    if user.username:
        rows.append([InlineKeyboardButton(
            text=f"Open @{user.username}",
            url=f"https://t.me/{user.username}",
        )])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def sender_id(markup: InlineKeyboardMarkup | None) -> int | None:
    if markup is None:
        return None
    data = markup.inline_keyboard[0][0].callback_data or ""
    if not data.startswith(PREFIX):
        return None
    return int(data.removeprefix(PREFIX))
