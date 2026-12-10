import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    bot_token: str
    owner_id: int
    webhook_url: str | None
    webhook_secret: str | None
    port: int


def load_config() -> Config:
    load_dotenv()
    return Config(
        bot_token=os.environ["BOT_TOKEN"],
        owner_id=int(os.environ["OWNER_ID"]),
        # Render sets RENDER_EXTERNAL_URL for web services automatically
        webhook_url=os.getenv("WEBHOOK_URL") or os.getenv("RENDER_EXTERNAL_URL"),
        webhook_secret=os.getenv("WEBHOOK_SECRET") or None,
        port=int(os.getenv("PORT", "8080")),
    )
