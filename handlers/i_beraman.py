from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from buttons.default import ijara_menu, Muddat_ijara, humans_menu, xona_button, sotix_button, reg,remont,uy_keyboard,vosita_button,number_button, davom_ettirish, main_menu
from states.i_ber_state import Kvstate

router = Router()


@router.message(F.text == "🔑Ijaraga beraman")
async def i_b(message: types. Message):
    await message.answer("""
Qanday turdagi binoni jaraga berasiz!
                         
Tugmalardan birini tanlang.👇
""", reply_markup=ijara_menu)
    
#-------kvarira bolimi-----
    
@router.message(F.text == "Kvartira")
async def k_b(message: types.Message, state: FSMContext):
    await message.answer("""
Qancha muddatga ijaraga berasiz!

Tugmalardan birini tanlang.👇
""", reply_markup=Muddat_ijara)
    await state.set_state(Kvstate.muddat)
    

@router.message(Kvstate.muddat)
async def kv_m(message: types.Message, state: FSMContext):
    await state.update_data(muddat=message.text)
    await message.answer("Qaysi tumandan?", reply_markup=reg)
    await state.set_state(Kvstate.tuman)


@router.message(Kvstate.tuman)
async def t_m(message: types.Message, state: FSMContext):
    await state.update_data(tuman=message.text)
    await message.answer("Kimlarga ijaraga ber?", reply_markup=humans_menu)
    await state.set_state(Kvstate.kimga)


    

@router.message(Kvstate.kimga)
async def km(message: types.Message, state: FSMContext):
    await state.update_data(kimga=message.text)
    await message.answer("""
nechi hona?
                        
Tugmalarni birini tanlang.👇
""", reply_markup=xona_button)
    await state.set_state(Kvstate.xona_s)





@router.message(Kvstate.xona_s)
async def x_s(message: types.Message, state: FSMContext):
    await state.update_data(xona_s=message.text)
    await message.answer("""
Maydoni necha kvadrat bo'lsin?
                         

Tugmalarni birini tanlang.👇
""", reply_markup=sotix_button)
    await state.set_state(Kvstate.maydoni)


@router.message(Kvstate.maydoni)
async def m_y(message: types.Message, state: FSMContext):
    await state.update_data(maydoni=message.text)
    await message.answer("""
Ta'mir qanday?
                         

Tugmalarni birini tanlang.👇
""", reply_markup=remont)
    await state.set_state(Kvstate.tamir)


@router.message(Kvstate.tamir)
async def t_a(message: types.Message, state: FSMContext):
    await state.update_data(tamir=message.text)
    await message.answer("""
Yevro tamir
                         

Binoda bor qo'shimcha jihozlarni quyidagi tugmalar yodamida tanlang.👇
""", reply_markup=uy_keyboard())
    await state.set_state(Kvstate.jihozlar)


@router.message(Kvstate.jihozlar)
async def j_h(message: types.Message, state: FSMContext):
    await state.update_data(jihozlar=message.text)
    await message.answer("""
shu belgini bosib rasimlarni yuklang.
                         

Rasimlar soni 10 tadan oshmasin.
""", reply_markup=types.ReplyKeyboardRemove())
    await state.set_state(Kvstate.rasm)



@router.message(Kvstate.rasm, F. photo)
async def k_v(message: types.Message, state: FSMContext):
    await state.update_data(rasm=message.photo[-1].file_id)
    await message.answer("""
Narx qancha ? (1 oy uchun )
                         

Tugmalardan birini tanlang.👇
""",)
    await state.set_state(Kvstate.narx)


@router.message(Kvstate.narx)
async def k_narx(message: types.Message, state: FSMContext):
    await state.update_data(k_narx=message.text)
    await message.answer("""
Vositachilik haqi bormi?
                         
Agar bo'lsa, necha foiz?
Vositachilik haqi yo'q Bo'lsa YO'Q tugmasini bosing. 👇
""", reply_markup= vosita_button )
    await state.set_state(Kvstate.makler)



@router.message(Kvstate.makler)
async def k_makler(message: types.Message, state: FSMContext):
    await state.update_data(makler=message.text)
    await message.answer("""
Telefon raqamini tuborish tugmasini bosing,

👉+998901234567  

""", reply_markup=number_button )
    await state.set_state(Kvstate.nomer)



@router.message(Kvstate.nomer,F.contact)
async def k_no(message: types.Message, state: FSMContext):
    await state.update_data(nomer=message.contact.phone_number)
    await message.answer("""
Qo'shimcha ma'lumot bolsa yozning.. Yoki..
                         
Davom etish tugmasini bosing.
""", reply_markup=davom_ettirish )
    await state.set_state(Kvstate.qoshimcha)



@router.message(Kvstate.qoshimcha)
async def kv_qoshimcha(message: types.Message, state: FSMContext):
    await state.update_data(qoshimcha = message.text)
    data = await state.get_data()
    manzil = data.get("tuman")
    tamir = data.get("tamir")
    maydon = data.get("maydoni")
    kimlarga = data.get("kimga")
    xona = data.get("xona_s")
    narx = data.get("k_narx")
    jihozlar = data.get("jihozlar")
    nomer = data.get("nomer")
    username = message.from_user.username
    text = f"""

🌟IJARA-CHI | KVARTIRA UZOQ MUDDATGA

📍 Manzil: {manzil}
🛠 Ta'mir: {tamir}
📐 Maydoni: {maydon}
👥 Kimlarga: {kimlarga}
🚪 Nechi xona: {xona}
💵 Narxi: {narx}
🤝 Vositachilik haqi: 50%
🔌 Jihozlar: {jihozlar}

✏️ @{username}
📱 {nomer}
"""
    await message.answer(text=text, reply_markup=main_menu)
    await state.clear()


