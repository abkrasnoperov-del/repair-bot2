import asyncio
import logging
import os
import re
from aiogram import Bot, Dispatcher, F, Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

API_TOKEN = os.getenv(8589149473:AAEcI9I358i6_wzrTSNPP0t1DlAQ_4m2ewA)
ADMIN_CHAT_ID = int(os.getenv(8517101463, 0))

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()
router = Router()
dp.include_router(router)

# --- Клавиатуры ---
def main_menu_kb()
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=Ремонт), KeyboardButton(text=Установка)]], resize_keyboard=True)

def start_kb()
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=start)]], resize_keyboard=True)

def type_install_kb()
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=Стиральная машина)], [KeyboardButton(text=Посудомоечная машина)]], resize_keyboard=True)

def built_in_kb()
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=Встраиваемая)], [KeyboardButton(text=Отдельно стоящая)]], resize_keyboard=True)

def type_repair_kb()
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=Стиральная машина)], [KeyboardButton(text=Посудомоечная машина)]], resize_keyboard=True)

def no_keyboard()
    return ReplyKeyboardRemove()

# --- Состояния ---
class OrderStates(StatesGroup)
    choosing_city = State()
    choosing_service = State()
    install_type_machine = State()
    install_built_in = State()
    repair_type_machine = State()
    repair_brand = State()
    repair_built_in = State()
    repair_problem = State()
    finished = State()  # 🔥 Всегда start после заявки

# --- ПРИВЕТСТВИЕ + ГОРОД ---
@router.message(CommandStart())
async def cmd_start(message Message, state FSMContext)
    await state.clear()
    await message.answer(
        Здравствуйте, я онлайн помощник частного мастера, 
        сейчас я быстро помогу Вам составить заявку и узнать стоимость услуги!nn
        В каком городе необходимо оказать услугу,
        reply_markup=no_keyboard()
    )
    await state.set_state(OrderStates.choosing_city)

@router.message(OrderStates.choosing_city)
async def choose_city(message Message, state FSMContext)
    await state.update_data(city=message.text.strip())
    await message.answer(Выберите услугу, reply_markup=main_menu_kb())
    await state.set_state(OrderStates.choosing_service)

# --- ВЫБОР УСЛУГИ ---
@router.message(OrderStates.choosing_service, F.text.in_([Ремонт, Установка]))
async def choose_service(message Message, state FSMContext)
    await state.update_data(service=message.text)
    if message.text == Установка
        await message.answer(Какую технику, reply_markup=type_install_kb())
        await state.set_state(OrderStates.install_type_machine)
    else
        await message.answer(Что ремонтируем, reply_markup=type_repair_kb())
        await state.set_state(OrderStates.repair_type_machine)

# ---------- УСТАНОВКА ----------
@router.message(OrderStates.install_type_machine, F.text.in_([Стиральная машина, Посудомоечная машина]))
async def install_machine(message Message, state FSMContext)
    await state.update_data(install_machine=message.text)
    await message.answer(Встраиваемая, reply_markup=built_in_kb())
    await state.set_state(OrderStates.install_built_in)

@router.message(OrderStates.install_built_in, F.text.in_([Встраиваемая, Отдельно стоящая]))
async def install_finish(message Message, state FSMContext)
    await state.update_data(install_built_in=message.text)
    await send_success_message(message, state)
    await send_install_to_admin(message, state)
    await state.set_state(OrderStates.finished)  # 🔥 Только start!

# ---------- РЕМОНТ ----------
@router.message(OrderStates.repair_type_machine, F.text.in_([Стиральная машина, Посудомоечная машина]))
async def repair_machine(message Message, state FSMContext)
    await state.update_data(repair_machine=message.text)
    await message.answer(fКакая у Вас {message.text.lower()}n🏷️ Введите марку, reply_markup=no_keyboard())
    await state.set_state(OrderStates.repair_brand)

@router.message(OrderStates.repair_brand
