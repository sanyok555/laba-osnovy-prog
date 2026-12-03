"""Усі роутери бота. Порядок підключення має значення (fallback — останній)."""
from aiogram import Router

from . import common, fallback, tasks


def get_routers() -> list[Router]:
    return [common.router, tasks.router, fallback.router]
