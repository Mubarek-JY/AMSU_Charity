import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

from config import Config, load_config
from handlers import owner, user

WEBHOOK_PATH = "/webhook"


def create_dispatcher(config: Config) -> Dispatcher:
    dispatcher = Dispatcher()
    # Order matters: the owner router must come first
    dispatcher.include_routers(
        owner.create_router(config.owner_id),
        user.create_router(config.owner_id),
    )
    return dispatcher


def run_webhook(bot: Bot, dispatcher: Dispatcher, config: Config) -> None:
    async def on_startup() -> None:
        await bot.set_webhook(
            config.webhook_url.rstrip("/") + WEBHOOK_PATH,
            secret_token=config.webhook_secret,
        )

    async def health(_: web.Request) -> web.Response:
        return web.Response(text="OK")

    dispatcher.startup.register(on_startup)
    app = web.Application()
    app.router.add_get("/", health)  # for UptimeRobot
    SimpleRequestHandler(
        dispatcher, bot, secret_token=config.webhook_secret
    ).register(app, path=WEBHOOK_PATH)
    setup_application(app, dispatcher, bot=bot)
    web.run_app(app, host="0.0.0.0", port=config.port)


async def run_polling(bot: Bot, dispatcher: Dispatcher) -> None:
    await bot.delete_webhook()
    await dispatcher.start_polling(bot)


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    config = load_config()
    if config.webhook_url and not config.webhook_secret:
        raise SystemExit("Set WEBHOOK_SECRET when running with a webhook.")

    bot = Bot(config.bot_token)
    dispatcher = create_dispatcher(config)

    if config.webhook_url:
        run_webhook(bot, dispatcher, config)
    else:
        asyncio.run(run_polling(bot, dispatcher))


if __name__ == "__main__":
    main()
