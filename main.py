from __future__ import annotations

import asyncio

from aiogram import Dispatcher

from app.bot import _make_bot, setup_dispatcher


async def main() -> None:
    dp = Dispatcher()
    setup_dispatcher(dp)
    bot = _make_bot()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
