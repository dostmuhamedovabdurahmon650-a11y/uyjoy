from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from buttons.default import *
from states.dacha_state import DachaState

router = Router()



@router.message(F.text == "Dacha")
async def dacha_i(message: types.Message, state: FSMContext):
    await message.answer("""
       Qaysi tumanda?
       Tugmalardan birini tanlang 👇                
    """, reply_markup=reg)
    await state.set_state(DachaState.ijara)
    
@router.message(DachaState.ijara)
async def dacha_muddati(message: types.Message, state: FSMContext):
    await state.update_data(ijara=message.text)
    await message.answer("Yotoqxonalar soni nechta? Tugmalardan birini tanlang 👇", reply_markup=xona_button)
    await state.set_state(DachaState.xona)
    
@router.message(DachaState.xona)
async def dacha_xona(message: types.Message, state: FSMContext):
    await state.update_data(xona=message.text)
    await message.answer("Ijaraning narxini kiriting. 👇", reply_markup=types.ReplyKeyboardRemove())
    await state.set_state(DachaState.narxi)
    
@router.message(DachaState.narxi)
async def dacha_narxi(message: types.Message, state: FSMContext):
    await state.update_data(narxi=message.text)
    await message.answer("Dam olish kunlari narxi qancha?👇")
    await state.set_state(DachaState.d_narxi)
    
@router.message(DachaState.d_narxi)
async def dacha_dam_narxi(message: types.Message, state: FSMContext):
    await state.update_data(d_narxi=message.text)
    await message.answer_photo("https://as2.ftcdn.net/v2/jpg/02/09/12/47/1000_F_209124760_sEIPfgAurKyrJMIUmdg2cLyiDdxZ8dBr.jpg", caption="Dacha rasmini yuboring. 👇")
    await state.set_state(DachaState.rasm)    
    
@router.message(DachaState.rasm, F.photo)
async def dacha_rasm(message: types.Message, state: FSMContext):
    await state.update_data(rasm=message.text)
    await message.answer("Telefon raqamingizni kiriting", reply_markup=number_button)
    await state.set_state(DachaState.number)
    
    
@router.message(DachaState.number, F.contact)
async def number(message: types.Message, state: FSMContext):
    await state.update_data(number=message.contact.phone_number) 
    data = await state.get_data()
    await message.answer(f"""
ijara {data['ijara']}
xona: {data['xona']}
narx: {data['narxi']}
d_narxi: {data['d_narxi']}
number: {data['number']}
    """, reply_markup=main_menu)
    
    
@router.message(F.text == "⬅️ Orqaga")
async def orqaga(message: types.Message, state: FSMContext):
    await message.answer("Oldingi bo‘limga qaytildi. Kerakli bo‘limni tanlang. 👇", reply_markup=main_menu)
    await state.clear()
    
@router.message(F.text == "Bosh sahifa")
async def bosh_sahifa(message: types.Message, state: FSMContext):
    await message.answer("Bosh sahifaga qaytildi. Kerakli bo‘limni tanlang. 👇", reply_markup=main_menu)
    await state.clear()
