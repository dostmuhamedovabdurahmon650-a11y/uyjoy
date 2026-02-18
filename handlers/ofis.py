from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from buttons.default import *

from states.ofis_state import OfisState

router = Router()


@router.message(F.text == "Ofis")
async def ofis_i(message: types.Message, state: FSMContext):
    await message.answer("""           
        Qaysi tumanda?
        Tugmalardan birini tanlang 👇                
    """, reply_markup=reg)
    await state.set_state(OfisState.ijara)
    
@router.message(OfisState.ijara)
async def ofis_muddati(message: types.Message, state: FSMContext):
    await state.update_data(muddati=message.text)
    await message.answer("Maydoni necha kvadrat bo'lsin? (m²) Tugmalardan birini tanlang 👇", reply_markup=xona_button)
    await state.set_state(OfisState.xona)
    
@router.message(OfisState.xona)
async def ofis_xona(message: types.Message, state: FSMContext):
    await state.update_data(xona=message.text)
    await message.answer("Ta'miri qanday? yozing", reply_markup=types.ReplyKeyboardRemove())
    await state.set_state(OfisState.tamir)
    
@router.message(OfisState.tamir)
async def ofis_tamir(message: types.Message, state: FSMContext):
    await state.update_data(tamir=message.text)
    await message.answer_photo("https://as2.ftcdn.net/v2/jpg/02/09/12/47/1000_F_209124760_sEIPfgAurKyrJMIUmdg2cLyiDdxZ8dBr.jpg", caption="Ofis rasmini yuboring. 👇")
    await state.set_state(OfisState.rasm)
    
@router.message(OfisState.rasm, F.photo)
async def ofis_rasm(message: types.Message, state: FSMContext):
    await state.update_data(rasm=message.text)
    await message.answer("Ijaraning narxini kiriting. 👇", reply_markup=types.ReplyKeyboardRemove())
    await state.set_state(OfisState.narxi)
    
@router.message(OfisState.narxi)
async def ofis_narxi(message: types.Message, state: FSMContext):
    await state.update_data(narxi=message.text)
    await message.answer("Vositachilik haqi bormi? Agar bo'lsa, necha foiz? Tugmalardan birini tanlang 👇", reply_markup=vosita_button)
    await state.set_state(OfisState.vosita_haqi)
    
@router.message(OfisState.vosita_haqi)
async def ofis_vosita_haqi(message: types.Message, state: FSMContext):
    await state.update_data(vosita_haqi=message.text)
    await message.answer("Telefon raqamingizni kiriting", reply_markup=number_button)
    await state.set_state(OfisState.number)


@router.message(OfisState.number, F.contact)
async def number(message: types.Message, state: FSMContext):
    await state.update_data(number=message.contact.phone_number)
    data = await state.get_data()
    await message.answer(f"""
Tumani: {data['muddati']}
Kvadrat: {data['xona']}
Ta'mir: {data['tamir']}
Narxi: {data['narxi']}
Vosita haqi: {data['vosita_haqi']}
Telefon raqami: {data['number']}
    """, reply_markup=main_menu)
    

