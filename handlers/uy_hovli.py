from aiogram import Router, types, F
from buttons.default import *
from aiogram.fsm.context import FSMContext
from states.uy_hovli_state import UyHovliState

router = Router()


@router.message(F.text == "Uy hovli")
async def i_b(message: types. Message, state: FSMContext):
    await message.answer("""
        Qancha muddatga ijaraga berasiz?
        Tugmalardan birini tanlang 👇                
""", reply_markup=uy_keyboard())
    await state.set_state(UyHovliState.ijara)


@router.message(UyHovliState.ijara)
async def uyhovli_muddati(message: types.Message, state: FSMContext):
    await state.update_data(ijara=message.text)
    await message.answer("Nechta sotix? 👇", reply_markup=uy_hovli_sotix_button)
    await state.set_state(UyHovliState.sotix)


    
    
@router.message(UyHovliState.sotix)
async def uyhovli_sotix(message: types.Message, state: FSMContext):
    await state.update_data(sotix=message.text)
    await message.answer("Kvadrat metrini kiriting. 👇", reply_markup=sotix_button)
    await state.set_state(UyHovliState.kvadrat)



    
@router.message(UyHovliState.kvadrat)
async def uyhovli_kvadrat(message: types.Message, state: FSMContext):
    await state.update_data(kvadrat=message.text)
    await message.answer("Nechta xona? 👇", reply_markup=xona_button)
    await state.set_state(UyHovliState.xona)



    
@router.message(UyHovliState.xona)
async def uyhovli_xona(message: types.Message, state: FSMContext):
    await state.update_data(xona=message.text)
    await message.answer("Nechchi qavat? 👇 yozing", reply_markup=types.ReplyKeyboardRemove())
    await state.set_state(UyHovliState.qavat)




    
@router.message(UyHovliState.qavat)
async def uyhovli_qavatt(message: types.Message, state: FSMContext):
    await state.update_data(qavat=message.text)
    await message.answer("Qanday ta’mirda? 👇 rasm yuboring")
    await state.set_state(UyHovliState.tamir)





    
@router.message(UyHovliState.tamir, F.photo)
async def uyhovli_rasmmm(message: types.Message, state: FSMContext):
    await state.update_data(rasm=message.text)
    await message.answer("Ijaraning narxini kiriting. 👇")
    await state.set_state(UyHovliState.narxi)


    

    
@router.message(UyHovliState.narxi)
async def uyhovli_narxi(message: types.Message, state: FSMContext):
    await state.update_data(narxi=message.text)
    await message.answer("Vosita haqini kiriting. 👇", reply_markup=vosita_button)
    await state.set_state(UyHovliState.vosita_haqi)




    
@router.message(UyHovliState.vosita_haqi)
async def uyhovli_vosita(message: types.Message, state: FSMContext):
    await state.update_data(vosita=message.text)

    data = await state.get_data()
    ijara = data.get("ijara")
    sotix = data.get("sotix")
    kvadrat = data.get("kvadrat")
    xona = data.get("xona")
    qavat = data.get("qavat")
    narx = data.get("narxi")
    username = message.from_user.username
    text = f"""

🌟IJARA-CHI | KVARTIRA UZOQ MUDDATGA

📍 Manzil: {ijara}
🛠 Ta'mir: {sotix}
📐 kvadrati: {kvadrat}
👥 xona: {xona}
🚪 qavat: {qavat}
💵 Narxi: {narx}
🤝 Vositachilik haqi: 50%

✏️ @{username}
"""
    await message.answer(text=text, reply_markup=main_menu)
    await state.clear()
