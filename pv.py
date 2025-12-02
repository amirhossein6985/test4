from pyrobale.objects import  *
from pyrobale.client import *
from pyrobale.filters import *
from pyrobale.exceptions import *
from pyrobale.StateMachine import *
import pyrobale
import requests
import unicodedata
import jdatetime
from datetime import datetime, date , timedelta
import os
import tempfile
import hijri_converter
import bs4
import json
import pytz
import statistics
import aiomysql
import asyncio
# token
bot = Client('414446939:aNv3cDgXVBuxvij6mxbi7IKY_3D65D6GxEA')


#دیکشنری و دیتابیس موقت ادمین
#M
admins = {
    1688651588 : {
        'add_admin' : True,
        'delete_admin' : True,
        'summery_amar' : True,
        'accurate_amar': True,
        'send_public_post': True,
        'block': True,
        'unblock': True,
        'ping': True

    },
    1116325620 : {
        'add_admin' : True,
        'delete_admin' : True,
        'summery_amar' : True,
        'accurate_amar': True,
        'send_public_post': True,
        'block': True,
        'unblock': True,
        'ping': True

    },
}

#پنل ادمین
#M
@bot.on_message()
async def adminpannel(message):
    if not message.text :
        return
    if not message.text == '🗃 پنل مدیریت':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    btnadmin = pyrobale.ReplyKeyboardMarkup()
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('👤 افزودن ادمین')
    if admins[adminid]['delete_admin']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('❌️ حذف ادمین')
        btnadmin.add_row()
    if admins[adminid]['summery_amar']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('📑 امار خلاصه')
    if admins[adminid]['accurate_amar']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('📒 امار دقیق')
        btnadmin.add_row()
    if admins[adminid]['block']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('🛑 بلاک کردن')
    if admins[adminid]['unblock']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('🛑 ان بلاک کردن')
        btnadmin.add_row()
    if admins[adminid]['send_public_post']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('📢 ارسال همگانی')
    if admins[adminid]['ping']:#مربوط به دیتابیس موقت #M
        btnadmin.add_button('🏓 پینگ')
        btnadmin.add_row()
    btnadmin.add_button('🔙 بازگشت')
    await message.reply('مدیر گرامی خوش امدید',reply_markup = btnadmin)

#افزودن ادمین
#M
async def addadminpanel(id):
    btn = InlineKeyboardMarkup()
    if admins[id]['add_admin']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ افزودن ادمین',callback_data=f'addadminacsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ افزودن ادمین',callback_data=f'addadminacsess1_{id}')
        btn.add_row()
    if admins[id]['delete_admin']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ حذف ادمین',callback_data=f'deleteadminacsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ حذف ادمین',callback_data=f'deleteadminacsess1_{id}')
        btn.add_row()
    if admins[id]['summery_amar']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ امار خلاصه',callback_data=f'summeryamaracsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ امار خلاصه',callback_data=f'summeryamaracsess1_{id}')
        btn.add_row()
    if admins[id]['accurate_amar']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ امار دقیق',callback_data=f'accurateamaracsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ امار دقیق',callback_data=f'accurateamaracsess1_{id}')
        btn.add_row()
    if admins[id]['block']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ بلاک کردن',callback_data=f'bockacsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ بلاک کردن',callback_data=f'blockacsess1_{id}')
        btn.add_row()
    if admins[id]['unblock']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ ان بلاک کردن',callback_data=f'unblockacsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ ان بلاک کردن',callback_data=f'unblockacsess1_{id}')
        btn.add_row()
    if admins[id]['send_public_post']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ ارسال همگانی',callback_data=f'sendpublicpostacsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ ارسال همگانی',callback_data=f'sendpublicpostacsess1_{id}')
        btn.add_row()
    if admins[id]['ping']:#مربوط به دیتابیس موقت #M
        btn.add_button('✅ پینگ',callback_data=f'pingacsess0_{id}')
        btn.add_row()
    else:
        btn.add_button('❌ پینگ',callback_data=f'pingacsess1_{id}')
        btn.add_row()
    btn.add_button('پایان',callback_data='endadminpannel')
    return btn
@bot.on_callback_query()
async def addadmincallack(call: pyrobale.CallbackQuery):
    if call.data.startswith('addadminacsess0_'):
        id = int(call.data.replace('addadminacsess0_','',1).strip())
        admins[id]['add_admin'] = False #مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('addadminacsess1_'):
        id = int(call.data.replace('addadminacsess1_','',1).strip())
        admins[id]['add_admin'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('deleteadminacsess0_'):
        id = int(call.data.replace('deleteadminacsess0_','',1).strip())
        admins[id]['delete_admin'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('deleteadminacsess1_'):
        id = int(call.data.replace('deleteadminacsess1_','',1).strip())
        admins[id]['delete_admin'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('summeryamaracsess0_'):
        id = int(call.data.replace('summeryamaracsess0_','',1).strip())
        admins[id]['summery_amar'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('summeryamaracsess1_'):
        id = int(call.data.replace('summeryamaracsess1_','',1).strip())
        admins[id]['summery_amar'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('accurateamaracsess0_'):
        id = int(call.data.replace('accurateamaracsess0_','',1).strip())
        admins[id]['accurate_amar'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('accurateamaracsess1_'):
        id = int(call.data.replace('accurateamaracsess1_','',1).strip())
        admins[id]['accurate_amar'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('bockacsess0_'):
        id = int(call.data.replace('bockacsess0_','',1).strip())
        admins[id]['block'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('blockacsess1_'):
        id = int(call.data.replace('blockacsess1_','',1).strip())
        admins[id]['block'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('unblockacsess0_'):
        id = int(call.data.replace('unblockacsess0_','',1).strip())
        admins[id]['unblock'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('unblockacsess1_'):
        id = int(call.data.replace('unblockacsess1_','',1).strip())
        admins[id]['unblock'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('sendpublicpostacsess0_'):
        id = int(call.data.replace('sendpublicpostacsess0_','',1).strip())
        admins[id]['send_public_post'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('sendpublicpostacsess1_'):
        id = int(call.data.replace('sendpublicpostacsess1_','',1).strip())
        admins[id]['send_public_post'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('pingacsess0_'):
        id = int(call.data.replace('pingacsess0_','',1).strip())
        admins[id]['ping'] = False#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data.startswith('pingacsess1_'):
        id = int(call.data.replace('pingacsess1_','',1).strip())
        admins[id]['ping'] = True#مربوط به دیتابیس موقت #M
        await bot.edit_message(call.chat.id,call.message.id,'دسترسی های ادمین را وارد کنید',reply_markup=await addadminpanel(id))
    elif call.data == 'endadminpannel':
        await bot.edit_message(call.chat.id,call.message.id,'ادمین ثبت شد')
@bot.on_message()
async def addadmin(message):
    if not message.text :
        return
    if not message.text == '👤 افزودن ادمین':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت #M
        await bot.send_message(message.chat.id,'📥 لطفاً *شناسه عددی* شخص مورد نظر را وارد کنید:')
        def check_username(m: pyrobale.Message):
            return (m.chat.id == message.chat.id and 
                m.user.id == message.user.id and 
                m.text)
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_username)
            if msg.text.isdigit():
                if int(msg.text) == msg.user.id :
                    await bot.send_message(msg.chat.id,'تو نمیتونی دسترسی خودتو تغییر بدی')
                elif not int(msg.text) in admins:
                    admins[int(msg.text)] =   {
        'add_admin' : False,
        'delete_admin' : False,
        'summery_amar' : False,
        'accurate_amar': False,
        'send_public_post': False,
        'block': False,
        'unblock': False,
        'ping': False

    }#مربوط به دیتابیس موقت #M          
                    await bot.send_message(msg.chat.id,'دسترسی ها ادمین را انتخاب کنید',reply_markup=await addadminpanel(int(msg.text)))
                else:
                    await bot.send_message(message.chat.id,'این کاربر قبلا ادمین بوده')
                
            else :
                await msg.reply('ایدی اشتباهه')
        except asyncio.TimeoutError:
            await bot.send_message(message.chat.id, "⏰ زمان به پایان رسید.")

#حذف ادمین
#M
@bot.on_message()
async def deleteadmin(message):
    if not message.text :
        return
    if not message.text == '❌️ حذف ادمین':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['delete_admin']:#مربوط به دیتابیس موقت #M
        await bot.send_message(message.chat.id,'📥 لطفاً *شناسه عددی* شخص مورد نظر را وارد کنید:')
        def check_username(m: pyrobale.Message):
            return (m.chat.id == message.chat.id and 
                m.user.id == message.user.id and 
                m.text)
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_username)
            if msg.text.isdigit():
                if int(msg.text) == msg.user.id :
                    await bot.send_message(msg.chat.id,'تو نمیتونی دسترسی خودتو تغییر بدی')
                elif int(msg.text) == 1688651588 :
                    await msg.reply('تو نمیتونی دسترسی های این فردو ت')
                elif int(msg.text) in admins:
                    admins.pop(int(msg.text))#مربوط به دیتابیس موقت #M
                    await bot.send_message(msg.chat.id,'ادمین حذف شد')
                else:
                    await bot.send_message(message.chat.id,'این کاربر ادمین نبود')
            else :
                await msg.reply('ایدی اشتباهه')
        except asyncio.TimeoutError:
            await bot.send_message(message.chat.id, "⏰ زمان به پایان رسید.")

#امار خلاصه
#M
@bot.on_message()
async def summery_amar(message):
    if not message.text :
        return
    if not message.text == '📑 امار خلاصه':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت  #M
        return
    adminid = message.user.id
    if admins[adminid]['summery_amar']:#مربوط به دیتابیس موقت  #M
        await bot.send_message(message.chat.id,'امار خلاصه :')#اینجا امار خلاصه رو بده که تعدا  گپ چنل ها و پیوی ها و مجموع رو بده
        return

#امار دقیق
#M
@bot.on_message()
async def accurate_amar(message):
    if not message.text :
        return
    if not message.text == '📒 امار دقیق':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['accurate_amar']:#مربوط به دیتابیس موقت #M
        await bot.send_message(message.chat.id,'امار دقیق :')#اینجا امار دقیق همه چیز رو سکسی بده
        return

#همگانی  #M
@bot.on_message()
async def hameganypannel(message):
    if not message.text :
        return
    if not message.text == '📢 ارسال همگانی':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت  #M
        btn = pyrobale.ReplyKeyboardMarkup()
        btn.add_button('ارسال همگانی به گروه ها')   
        btn.add_button('ارسال همگانی به کانال ها')
        btn.add_row()
        btn.add_button('ارسال همگانی به پیوی ها')
        btn.add_button('ارسال همگانی کلی ')
        btn.add_row()
        btn.add_button('🔙 بازگشت')
        await bot.send_message(message.chat.id,"نوع همگانی را انتخاب کنید",reply_markup=btn)
@bot.on_message()
async def hamegany_group(message):
    if not message.text :
        return
    if not message.text == 'ارسال همگانی به گروه ها':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت  #M
        await bot.send_message(message.chat.id,"⏰ *مرحله ۱ از ۳ - زمان شروع*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"ساعت ارسال پیام همگانی را بنویسید:\n\n"
        f"📝 *فرمت:* ۱۴:۳۰\n"
        f"🕐 *زمان فعلی:* {datetime.now().strftime('%H:%M')}\n\n"
        f"💡 *نکته:*\n"
        f"اگر زمان وارد شده گذشته باشد، برای فردای همان روز در نظر گرفته می‌شود\n"
        f'درصورت انصراف دستور /cancel را وارد کنید.\n'
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
        chat_id = message.chat.id
        user_id = message.user.id
        def check_time(m: pyrobale.Message):
            return m.chat.id == chat_id and m.user.id == user_id and m.text
    
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_time)
            if msg.text == '/cancel':
                await bot.send_message(msg.chat.id,'عملیات لغو شد')
                return
            try:
                h, mi = map(int, msg.text.split(":"))
                now = datetime.now()
                start_time = now.replace(hour=h, minute=mi, second=0, microsecond=0)
                if start_time <= now:
                    start_time += timedelta(days=1)
                await bot.send_message(chat_id,
                    f"📝 *مرحله ۲  از ۳ - تنظیم کپشن*\n"
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                    f"لطفاً کپشن پیام همگانی را ارسال :\n\n"
                    f"💡 *راهنما:*\n"
                    f"• برای پست بدون کپشن /skip ارسال کنید\n"
                    f"• کپشن به پست‌های رسانه‌ای اضافه می‌شود و به پست های فورواردی نیز اصافه نمیشود\n"
                    f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬")
    
                def check_caption(m: pyrobale.Message):
                    return m.chat.id == chat_id and m.user.id == user_id and m.text
    
                try:
                    msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_caption)
        
                    caption = ""
                    if msg.text == '/cancel':
                        await bot.send_message(msg.chat.id,'عملیات لغو شد')
                        return
                    if msg.text and msg.text != "/skip":
                        caption = msg.text
        
                    await bot.send_message(chat_id,
                f"📨 *دریافت پست‌*\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"🔸 *محل :گروه* \n"
                f"🔸 *زمان شروع:* {start_time.strftime('%H:%M')}\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"حالا پست‌ را ارسال کنید:\n\n"
                f"💡 *انواع پست قابل قبول:*\n"
                f"• 📝 متن\n• 🖼️ عکس\n• 🎬 ویدیو\n• 🔊 صدا\n"
                f"• 📄 فایل\n• 🎵 موزیک\n•↩️ فوروارد\n"
                f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
            )
            
            
            
                    await bot.send_message(chat_id, f"*📤 پست را ارسال کنید:*")
                
                    def check_post(m: pyrobale.Message):
                        return m.chat.id == chat_id and m.user.id == user_id
                
                    try:
                        if msg.text == '/cancel':
                            await bot.send_message(msg.chat.id,'عملیات لغو شد')
                            return
                        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_post)
                        post = {"type": None, "file_id": None, "content": None, "caption": None}

                        if msg.forward_origin:
                            post["type"] = "forward"
                            post["file_id"] = msg
                        elif msg.text:
                            post["type"] = "text"
                            post["content"] = msg.text
                        elif msg.photo:
                            post["type"] = "photo"
                            post["file_id"] = extract_file_id(msg.photo)
                            post["caption"] = msg.caption or ""
                        elif msg.video:
                            post["type"] = "video"
                            post["file_id"] = extract_file_id(msg.video)
                            post["caption"] = msg.caption or ""
                        elif msg.audio:
                            post["type"] = "audio"
                            post["file_id"] = extract_file_id(msg.audio)
                            post["caption"] = msg.caption or ""
                        elif msg.document:
                            post["type"] = "document"
                            post["file_id"] = extract_file_id(msg.document)
                            post["caption"] = msg.caption or ""
                        elif msg.voice:
                            post["type"] = "voice"
                            post["file_id"] = extract_file_id(msg.voice)
                            post["caption"] = msg.caption or ""
                        elif msg.gif:
                            post["type"] = "animation"
                            post["file_id"] = extract_file_id(msg.animation)
                            post["caption"] = msg.caption or ""
                            
                        await bot.send_message(chat_id, f"✅ پست  دریافت شد.")
                        try:
                            now = datetime.now()
                            wait_seconds = max((start_time - now).total_seconds(), 0)
                            if wait_seconds > 0:
                                await asyncio.sleep(wait_seconds)

                            if post["type"] == "text":
                                content = post["content"] or ""
                                
                                
                            else:
                                post_caption = post.get("caption", "") or ""
                                if caption and post_caption:
                                    combined_caption = post_caption + "\n\n" + caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif caption:
                                    combined_caption = caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif post_caption:
                                    combined_caption = post_caption + "\n\n[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                else:
                                    combined_caption = "[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                #این قسمت باید بجای چت ایدی یه چیزی بزنی به کل چت ایدی های گروه ها بفرسته چه اونایی که ثبت شدن چه ثبت نشدن  #M
                                if post["type"] == "forward" and post["file_id"] :
                                    mess = post["file_id"]
                                    await mess.forward(chat_id=1688651588)
                                elif post["type"] == "photo" and post["file_id"]:
                                    await bot.send_photo(chat_id=1688651588, photo=post["file_id"], caption=combined_caption)
                                elif post["type"] == "video" and post["file_id"]:
                                    await bot.send_video(chat_id=1688651588, video=post["file_id"], caption=combined_caption)
                                elif post["type"] == "audio" and post["file_id"]:
                                    await bot.send_audio(chat_id=1688651588, audio=post["file_id"], caption=combined_caption)
                                elif post["type"] == "document" and post["file_id"]:
                                    await bot.send_document(chat_id=1688651588, document=post["file_id"], caption=combined_caption)
                                elif post["type"] == "voice" and post["file_id"]:
                                    await bot.send_voice(chat_id=1688651588, voice=post["file_id"], caption=combined_caption)
                                elif post["type"] == "animation" and post["file_id"]:
                                    await bot.send_animation(chat_id=1688651588, animation=post["file_id"], caption=combined_caption)


                            
                            
                            await bot.send_message(chat_id, f"✅ *پست با موفقیت ارسال شد*")#سکسیش کن مثلا تعداد جاهایی که ارسال شده هم بنویسه  #M
                            
                        except Exception as e:
                            await bot.send_message(chat_id, f"❌ *خطا در ارسال پست *\n💬 {str(e)}")
                    except asyncio.TimeoutError:
                            await bot.send_message(chat_id, "⏰ زمان دریافت پست به پایان رسید.")
            
                except asyncio.TimeoutError:
                    await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
                    

            except:
                await bot.send_message(chat_id, "❌ فرمت اشتباه است.")
                
            
        except asyncio.TimeoutError:
            await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
@bot.on_message()
async def hameguny_channel(message):
    if not message.text :
        return
    if not message.text == 'ارسال همگانی به کانال ها':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت  #M
        await bot.send_message(message.chat.id,"⏰ *مرحله ۱ از ۳ - زمان شروع*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"ساعت ارسال پیام همگانی را بنویسید:\n\n"
        f"📝 *فرمت:* ۱۴:۳۰\n"
        f"🕐 *زمان فعلی:* {datetime.now().strftime('%H:%M')}\n\n"
        f"💡 *نکته:*\n"
        f"اگر زمان وارد شده گذشته باشد، برای فردای همان روز در نظر گرفته می‌شود\n"
        f'درصورت انصراف دستور /cancel را وارد کنید.\n'
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
        chat_id = message.chat.id
        user_id = message.user.id
        def check_time(m: pyrobale.Message):
            return m.chat.id == chat_id and m.user.id == user_id and m.text
    
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_time)
            if msg.text == '/cancel':
                await bot.send_message(msg.chat.id,'عملیات لغو شد')
                return
            try:
                h, mi = map(int, msg.text.split(":"))
                now = datetime.now()
                start_time = now.replace(hour=h, minute=mi, second=0, microsecond=0)
                if start_time <= now:
                    start_time += timedelta(days=1)
                await bot.send_message(chat_id,
                    f"📝 *مرحله ۲  از ۳ - تنظیم کپشن*\n"
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                    f"لطفاً کپشن پیام همگانی را ارسال :\n\n"
                    f"💡 *راهنما:*\n"
                    f"• برای پست بدون کپشن /skip ارسال کنید\n"
                    f"• کپشن به پست‌های رسانه‌ای اضافه می‌شود و به پست های فورواردی نیز اصافه نمیشود\n"
                    f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬")
    
                def check_caption(m: pyrobale.Message):
                    return m.chat.id == chat_id and m.user.id == user_id and m.text
    
                try:
                    msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_caption)
        
                    caption = ""
                    if msg.text == '/cancel':
                        await bot.send_message(msg.chat.id,'عملیات لغو شد')
                        return
                    if msg.text and msg.text != "/skip":
                        caption = msg.text
        
                    await bot.send_message(chat_id,
                f"📨 *دریافت پست‌*\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"🔸 *محل : کانال ها* \n"
                f"🔸 *زمان شروع:* {start_time.strftime('%H:%M')}\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"حالا پست‌ را ارسال کنید:\n\n"
                f"💡 *انواع پست قابل قبول:*\n"
                f"• 📝 متن\n• 🖼️ عکس\n• 🎬 ویدیو\n• 🔊 صدا\n"
                f"• 📄 فایل\n• 🎵 موزیک\n•↩️ فوروارد\n"
                f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
            )
            
            
            
                    await bot.send_message(chat_id, f"*📤 پست را ارسال کنید:*")
                
                    def check_post(m: pyrobale.Message):
                        return m.chat.id == chat_id and m.user.id == user_id
                
                    try:
                        if msg.text == '/cancel':
                            await bot.send_message(msg.chat.id,'عملیات لغو شد')
                            return
                        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_post)
                        post = {"type": None, "file_id": None, "content": None, "caption": None}

                        if msg.forward_origin:
                            post["type"] = "forward"
                            post["file_id"] = msg
                        elif msg.text:
                            post["type"] = "text"
                            post["content"] = msg.text
                        elif msg.photo:
                            post["type"] = "photo"
                            post["file_id"] = extract_file_id(msg.photo)
                            post["caption"] = msg.caption or ""
                        elif msg.video:
                            post["type"] = "video"
                            post["file_id"] = extract_file_id(msg.video)
                            post["caption"] = msg.caption or ""
                        elif msg.audio:
                            post["type"] = "audio"
                            post["file_id"] = extract_file_id(msg.audio)
                            post["caption"] = msg.caption or ""
                        elif msg.document:
                            post["type"] = "document"
                            post["file_id"] = extract_file_id(msg.document)
                            post["caption"] = msg.caption or ""
                        elif msg.voice:
                            post["type"] = "voice"
                            post["file_id"] = extract_file_id(msg.voice)
                            post["caption"] = msg.caption or ""
                        elif msg.gif:
                            post["type"] = "animation"
                            post["file_id"] = extract_file_id(msg.animation)
                            post["caption"] = msg.caption or ""
                            
                        await bot.send_message(chat_id, f"✅ پست  دریافت شد.")
                        try:
                            now = datetime.now()
                            wait_seconds = max((start_time - now).total_seconds(), 0)
                            if wait_seconds > 0:
                                await asyncio.sleep(wait_seconds)

                            if post["type"] == "text":
                                content = post["content"] or ""
                                
                                
                            else:
                                post_caption = post.get("caption", "") or ""
                                if caption and post_caption:
                                    combined_caption = post_caption + "\n\n" + caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif caption:
                                    combined_caption = caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif post_caption:
                                    combined_caption = post_caption + "\n\n[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                else:
                                    combined_caption = "[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                #این قسمت باید بجای چت ایدی یه چیزی بزنی به کل چت ایدی های کانال ها بفرسته   #M
                                if post["type"] == "forward" and post["file_id"] :
                                    mess = post["file_id"]
                                    await mess.forward(chat_id=1688651588)
                                elif post["type"] == "photo" and post["file_id"]:
                                    await bot.send_photo(chat_id=1688651588, photo=post["file_id"], caption=combined_caption)
                                elif post["type"] == "video" and post["file_id"]:
                                    await bot.send_video(chat_id=1688651588, video=post["file_id"], caption=combined_caption)
                                elif post["type"] == "audio" and post["file_id"]:
                                    await bot.send_audio(chat_id=1688651588, audio=post["file_id"], caption=combined_caption)
                                elif post["type"] == "document" and post["file_id"]:
                                    await bot.send_document(chat_id=1688651588, document=post["file_id"], caption=combined_caption)
                                elif post["type"] == "voice" and post["file_id"]:
                                    await bot.send_voice(chat_id=1688651588, voice=post["file_id"], caption=combined_caption)
                                elif post["type"] == "animation" and post["file_id"]:
                                    await bot.send_animation(chat_id=1688651588, animation=post["file_id"], caption=combined_caption)


                            
                            
                            await bot.send_message(chat_id, f"✅ *پست با موفقیت ارسال شد*")#سکسیش کن مثلا تعداد جاهایی که ارسال شده هم بنویسه  #M
                            
                        except Exception as e:
                            await bot.send_message(chat_id, f"❌ *خطا در ارسال پست *\n💬 {str(e)}")
                    except asyncio.TimeoutError:
                            await bot.send_message(chat_id, "⏰ زمان دریافت پست به پایان رسید.")
            
                except asyncio.TimeoutError:
                    await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
                    

            except:
                await bot.send_message(chat_id, "❌ فرمت اشتباه است.")
                
            
        except asyncio.TimeoutError:
            await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
@bot.on_message()
async def hamegany_private(message):
    if not message.text :
        return
    if not message.text == 'ارسال همگانی به پیوی ها':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت  #M
        await bot.send_message(message.chat.id,"⏰ *مرحله ۱ از ۳ - زمان شروع*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"ساعت ارسال پیام همگانی را بنویسید:\n\n"
        f"📝 *فرمت:* ۱۴:۳۰\n"
        f"🕐 *زمان فعلی:* {datetime.now().strftime('%H:%M')}\n\n"
        f"💡 *نکته:*\n"
        f"اگر زمان وارد شده گذشته باشد، برای فردای همان روز در نظر گرفته می‌شود\n"
        f'درصورت انصراف دستور /cancel را وارد کنید.\n'
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
        chat_id = message.chat.id
        user_id = message.user.id
        def check_time(m: pyrobale.Message):
            return m.chat.id == chat_id and m.user.id == user_id and m.text
    
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_time)
            if msg.text == '/cancel':
                await bot.send_message(msg.chat.id,'عملیات لغو شد')
                return
            try:
                h, mi = map(int, msg.text.split(":"))
                now = datetime.now()
                start_time = now.replace(hour=h, minute=mi, second=0, microsecond=0)
                if start_time <= now:
                    start_time += timedelta(days=1)
                await bot.send_message(chat_id,
                    f"📝 *مرحله ۲  از ۳ - تنظیم کپشن*\n"
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                    f"لطفاً کپشن پیام همگانی را ارسال :\n\n"
                    f"💡 *راهنما:*\n"
                    f"• برای پست بدون کپشن /skip ارسال کنید\n"
                    f"• کپشن به پست‌های رسانه‌ای اضافه می‌شود و به پست های فورواردی نیز اصافه نمیشود\n"
                    f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬")
    
                def check_caption(m: pyrobale.Message):
                    return m.chat.id == chat_id and m.user.id == user_id and m.text
    
                try:
                    msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_caption)
        
                    caption = ""
                    if msg.text == '/cancel':
                        await bot.send_message(msg.chat.id,'عملیات لغو شد')
                        return
                    if msg.text and msg.text != "/skip":
                        caption = msg.text
        
                    await bot.send_message(chat_id,
                f"📨 *دریافت پست‌*\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"🔸 *محل : پیوی* \n"
                f"🔸 *زمان شروع:* {start_time.strftime('%H:%M')}\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"حالا پست‌ را ارسال کنید:\n\n"
                f"💡 *انواع پست قابل قبول:*\n"
                f"• 📝 متن\n• 🖼️ عکس\n• 🎬 ویدیو\n• 🔊 صدا\n"
                f"• 📄 فایل\n• 🎵 موزیک\n•↩️ فوروارد\n"
                f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
            )
            
            
            
                    await bot.send_message(chat_id, f"*📤 پست را ارسال کنید:*")
                
                    def check_post(m: pyrobale.Message):
                        return m.chat.id == chat_id and m.user.id == user_id
                
                    try:
                        if msg.text == '/cancel':
                            await bot.send_message(msg.chat.id,'عملیات لغو شد')
                            return
                        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_post)
                        post = {"type": None, "file_id": None, "content": None, "caption": None}

                        if msg.forward_origin:
                            post["type"] = "forward"
                            post["file_id"] = msg
                        elif msg.text:
                            post["type"] = "text"
                            post["content"] = msg.text
                        elif msg.photo:
                            post["type"] = "photo"
                            post["file_id"] = extract_file_id(msg.photo)
                            post["caption"] = msg.caption or ""
                        elif msg.video:
                            post["type"] = "video"
                            post["file_id"] = extract_file_id(msg.video)
                            post["caption"] = msg.caption or ""
                        elif msg.audio:
                            post["type"] = "audio"
                            post["file_id"] = extract_file_id(msg.audio)
                            post["caption"] = msg.caption or ""
                        elif msg.document:
                            post["type"] = "document"
                            post["file_id"] = extract_file_id(msg.document)
                            post["caption"] = msg.caption or ""
                        elif msg.voice:
                            post["type"] = "voice"
                            post["file_id"] = extract_file_id(msg.voice)
                            post["caption"] = msg.caption or ""
                        elif msg.gif:
                            post["type"] = "animation"
                            post["file_id"] = extract_file_id(msg.animation)
                            post["caption"] = msg.caption or ""
                            
                        await bot.send_message(chat_id, f"✅ پست  دریافت شد.")
                        try:
                            now = datetime.now()
                            wait_seconds = max((start_time - now).total_seconds(), 0)
                            if wait_seconds > 0:
                                await asyncio.sleep(wait_seconds)

                            if post["type"] == "text":
                                content = post["content"] or ""
                                
                                
                            else:
                                post_caption = post.get("caption", "") or ""
                                if caption and post_caption:
                                    combined_caption = post_caption + "\n\n" + caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif caption:
                                    combined_caption = caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif post_caption:
                                    combined_caption = post_caption + "\n\n[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                else:
                                    combined_caption = "[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                #این قسمت باید بجای چت ایدی یه چیزی بزنی به کل چت ایدی های پیوی ها بفرسته   #M
                                if post["type"] == "forward" and post["file_id"] :
                                    mess = post["file_id"]
                                    await mess.forward(chat_id=1688651588)
                                elif post["type"] == "photo" and post["file_id"]:
                                    await bot.send_photo(chat_id=1688651588, photo=post["file_id"], caption=combined_caption)
                                elif post["type"] == "video" and post["file_id"]:
                                    await bot.send_video(chat_id=1688651588, video=post["file_id"], caption=combined_caption)
                                elif post["type"] == "audio" and post["file_id"]:
                                    await bot.send_audio(chat_id=1688651588, audio=post["file_id"], caption=combined_caption)
                                elif post["type"] == "document" and post["file_id"]:
                                    await bot.send_document(chat_id=1688651588, document=post["file_id"], caption=combined_caption)
                                elif post["type"] == "voice" and post["file_id"]:
                                    await bot.send_voice(chat_id=1688651588, voice=post["file_id"], caption=combined_caption)
                                elif post["type"] == "animation" and post["file_id"]:
                                    await bot.send_animation(chat_id=1688651588, animation=post["file_id"], caption=combined_caption)


                            
                            
                            await bot.send_message(chat_id, f"✅ *پست با موفقیت ارسال شد*")#سکسیش کن مثلا تعداد جاهایی که ارسال شده هم بنویسه  #M
                            
                        except Exception as e:
                            await bot.send_message(chat_id, f"❌ *خطا در ارسال پست *\n💬 {str(e)}")
                    except asyncio.TimeoutError:
                            await bot.send_message(chat_id, "⏰ زمان دریافت پست به پایان رسید.")
            
                except asyncio.TimeoutError:
                    await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
                    

            except:
                await bot.send_message(chat_id, "❌ فرمت اشتباه است.")
                
            
        except asyncio.TimeoutError:
            await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
@bot.on_message()
async def hammegany_all(message):
    if not message.text :
        return
    if not message.text == 'ارسال همگانی کلی':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['add_admin']:#مربوط به دیتابیس موقت  #M
        await bot.send_message(message.chat.id,"⏰ *مرحله ۱ از ۳ - زمان شروع*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"ساعت ارسال پیام همگانی را بنویسید:\n\n"
        f"📝 *فرمت:* ۱۴:۳۰\n"
        f"🕐 *زمان فعلی:* {datetime.now().strftime('%H:%M')}\n\n"
        f"💡 *نکته:*\n"
        f"اگر زمان وارد شده گذشته باشد، برای فردای همان روز در نظر گرفته می‌شود\n"
        f'درصورت انصراف دستور /cancel را وارد کنید.\n'
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
        chat_id = message.chat.id
        user_id = message.user.id
        def check_time(m: pyrobale.Message):
            return m.chat.id == chat_id and m.user.id == user_id and m.text
    
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_time)
            if msg.text == '/cancel':
                await bot.send_message(msg.chat.id,'عملیات لغو شد')
                return
            try:
                h, mi = map(int, msg.text.split(":"))
                now = datetime.now()
                start_time = now.replace(hour=h, minute=mi, second=0, microsecond=0)
                if start_time <= now:
                    start_time += timedelta(days=1)
                await bot.send_message(chat_id,
                    f"📝 *مرحله ۲  از ۳ - تنظیم کپشن*\n"
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                    f"لطفاً کپشن پیام همگانی را ارسال :\n\n"
                    f"💡 *راهنما:*\n"
                    f"• برای پست بدون کپشن /skip ارسال کنید\n"
                    f"• کپشن به پست‌های رسانه‌ای اضافه می‌شود و به پست های فورواردی نیز اصافه نمیشود\n"
                    f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬")
    
                def check_caption(m: pyrobale.Message):
                    return m.chat.id == chat_id and m.user.id == user_id and m.text
    
                try:
                    msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_caption)
        
                    caption = ""
                    if msg.text == '/cancel':
                        await bot.send_message(msg.chat.id,'عملیات لغو شد')
                        return
                    if msg.text and msg.text != "/skip":
                        caption = msg.text
        
                    await bot.send_message(chat_id,
                f"📨 *دریافت پست‌*\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"🔸 *محل : همه جا* \n"
                f"🔸 *زمان شروع:* {start_time.strftime('%H:%M')}\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"حالا پست‌ را ارسال کنید:\n\n"
                f"💡 *انواع پست قابل قبول:*\n"
                f"• 📝 متن\n• 🖼️ عکس\n• 🎬 ویدیو\n• 🔊 صدا\n"
                f"• 📄 فایل\n• 🎵 موزیک\n•↩️ فوروارد\n"
                f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
            )
            
            
            
                    await bot.send_message(chat_id, f"*📤 پست را ارسال کنید:*")
                
                    def check_post(m: pyrobale.Message):
                        return m.chat.id == chat_id and m.user.id == user_id
                
                    try:
                        if msg.text == '/cancel':
                            await bot.send_message(msg.chat.id,'عملیات لغو شد')
                            return
                        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_post)
                        post = {"type": None, "file_id": None, "content": None, "caption": None}

                        if msg.forward_origin:
                            post["type"] = "forward"
                            post["file_id"] = msg
                        elif msg.text:
                            post["type"] = "text"
                            post["content"] = msg.text
                        elif msg.photo:
                            post["type"] = "photo"
                            post["file_id"] = extract_file_id(msg.photo)
                            post["caption"] = msg.caption or ""
                        elif msg.video:
                            post["type"] = "video"
                            post["file_id"] = extract_file_id(msg.video)
                            post["caption"] = msg.caption or ""
                        elif msg.audio:
                            post["type"] = "audio"
                            post["file_id"] = extract_file_id(msg.audio)
                            post["caption"] = msg.caption or ""
                        elif msg.document:
                            post["type"] = "document"
                            post["file_id"] = extract_file_id(msg.document)
                            post["caption"] = msg.caption or ""
                        elif msg.voice:
                            post["type"] = "voice"
                            post["file_id"] = extract_file_id(msg.voice)
                            post["caption"] = msg.caption or ""
                        elif msg.gif:
                            post["type"] = "animation"
                            post["file_id"] = extract_file_id(msg.animation)
                            post["caption"] = msg.caption or ""
                            
                        await bot.send_message(chat_id, f"✅ پست  دریافت شد.")
                        try:
                            now = datetime.now()
                            wait_seconds = max((start_time - now).total_seconds(), 0)
                            if wait_seconds > 0:
                                await asyncio.sleep(wait_seconds)

                            if post["type"] == "text":
                                content = post["content"] or ""
                                
                                
                            else:
                                post_caption = post.get("caption", "") or ""
                                if caption and post_caption:
                                    combined_caption = post_caption + "\n\n" + caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif caption:
                                    combined_caption = caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif post_caption:
                                    combined_caption = post_caption + "\n\n[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                else:
                                    combined_caption = "[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                 #این قسمت باید بجای چت ایدی یه چیزی بزنی به کل چت ایدی های ربات بفرسته یعنی به پیوی ها کانال ها و گروه  #M
                                if post["type"] == "forward" and post["file_id"] :
                                    mess = post["file_id"]
                                    await mess.forward(chat_id=1688651588)
                                elif post["type"] == "photo" and post["file_id"]:
                                    await bot.send_photo(chat_id=1688651588, photo=post["file_id"], caption=combined_caption)
                                elif post["type"] == "video" and post["file_id"]:
                                    await bot.send_video(chat_id=1688651588, video=post["file_id"], caption=combined_caption)
                                elif post["type"] == "audio" and post["file_id"]:
                                    await bot.send_audio(chat_id=1688651588, audio=post["file_id"], caption=combined_caption)
                                elif post["type"] == "document" and post["file_id"]:
                                    await bot.send_document(chat_id=1688651588, document=post["file_id"], caption=combined_caption)
                                elif post["type"] == "voice" and post["file_id"]:
                                    await bot.send_voice(chat_id=1688651588, voice=post["file_id"], caption=combined_caption)
                                elif post["type"] == "animation" and post["file_id"]:
                                    await bot.send_animation(chat_id=1688651588, animation=post["file_id"], caption=combined_caption)


                            
                            
                            await bot.send_message(chat_id, f"✅ *پست با موفقیت ارسال شد*")#سکسیش کن مثلا تعداد جاهایی که ارسال شده هم بنویسه  #M
                            
                        except Exception as e:
                            await bot.send_message(chat_id, f"❌ *خطا در ارسال پست *\n💬 {str(e)}")
                    except asyncio.TimeoutError:
                            await bot.send_message(chat_id, "⏰ زمان دریافت پست به پایان رسید.")
            
                except asyncio.TimeoutError:
                    await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
                    

            except:
                await bot.send_message(chat_id, "❌ فرمت اشتباه است.")
                
            
        except asyncio.TimeoutError:
            await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")

#بلاک کردن
#M
@bot.on_message()
async def deleteadmin(message):
    if not message.text :
        return
    if not message.text == '🛑 بلاک کردن':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['delete_admin']:#مربوط به دیتابیس موقت #M
        await bot.send_message(message.chat.id,'📥 لطفاً *شناسه عددی* یا *تگ* را وارد کنید:')
        def check_username(m: pyrobale.Message):
            return (m.chat.id == message.chat.id and 
                m.user.id == message.user.id and 
                m.text)
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_username)
            if msg.text.isdigit():
                if int(msg.text) == msg.user.id :
                    await bot.send_message(msg.chat.id,'تو نمیتونی دسترسی خودتو تغییر بدی')
                else:
                    #اینجا ایدی رو اد کن به لیست بلاک که بعدا تو تگ های بعدی میگم باهاش چیکار کنیم
                    try:
                        await bot.send_message(chat_id=int(msg.text),text='به درخواست مالکینم این چت به لیست بلاک اضافه شد')
                        await bot.leave_chat(int(msg.text))
                    except Exception as e:
                        return
                    await msg.reply('ایدی بلاک شد')
                    
                        
            else :
                #اینجا پیامو اضاف کن به لیست تگ های بن که بعدا با تگ ها کارداریم میگم
                await msg.reply('تگ بلاک شد')
        except asyncio.TimeoutError:
            await bot.send_message(message.chat.id, "⏰ زمان به پایان رسید.")
@bot.on_message()
async def deleteadmin(message):
    if not message.text :
        return
    if not message.text == '🛑 بلاک کردن':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    adminid = message.user.id
    if admins[adminid]['delete_admin']:#مربوط به دیتابیس موقت #M
        await bot.send_message(message.chat.id,'📥 لطفاً *شناسه عددی* یا *تگ* را وارد کنید:')
        def check_username(m: pyrobale.Message):
            return (m.chat.id == message.chat.id and 
                m.user.id == message.user.id and 
                m.text)
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_username)
            if msg.text.isdigit():
                if int(msg.text) == msg.user.id :
                    await bot.send_message(msg.chat.id,'تو نمیتونی دسترسی خودتو تغییر بدی')
                else:
                    #اینجا ایدی رو ان بلاک کن
                    await msg.reply('ایدی ان بلاک شد')
                    
                        
            else :
                #اینج تگو ان بلاک کن
                await msg.reply('تگ ان بلاک شد')
        except asyncio.TimeoutError:
            await bot.send_message(message.chat.id, "⏰ زمان به پایان رسید.")
                       

#پینگ
_shared_http_session: aiohttp.ClientSession | None = None
async def get_shared_session():
    global _shared_http_session
    if _shared_http_session and not _shared_http_session.closed:
        return _shared_http_session

    # TCPConnector با keepalive پیش‌فرض
    connector = aiohttp.TCPConnector(limit=10, keepalive_timeout=75)
    _shared_http_session = aiohttp.ClientSession(connector=connector)
    return _shared_http_session
async def warmup_connection(session: aiohttp.ClientSession, url: str, timeout: float = 2.0):
    """
    یک درخواست سریع برای گرم‌کردن DNS/TCP/TLS
    (اجازه میده دستۀ بعدی پینگ هزینه handshake رو نداشته باشه)
    """
    try:
        async with session.get(url, timeout=timeout) as r:
            # فقط یک بایت بخوان تا پاسخ سرور گرفته شده باشه
            await r.content.read(1)
    except Exception:
        # ما قصد نداریم خطا رو پرت کنیم؛ فقط سعی می‌کنیم گرم کنیم
        return
async def real_ping_samples(bot_token: str, samples: int = 5, timeout: float = 5.0) -> dict:
    """
    نمونه‌گیری پینگ واقعی با reuse connection.
    برمی‌گرداند: {'samples': [...], 'min': x, 'mean': y, 'median': z}
    مقادیر بر حسب میلی‌ثانیه (int)
    """
    session = await get_shared_session()
    url = f"https://api.bale.ai/bot{bot_token}/getUpdates?limit=1"

    # گرم‌کردن یکبار (DNS + TCP + TLS)
    await warmup_connection(session, url, timeout=timeout)

    results = []
    for i in range(samples):
        start = time.perf_counter()
        try:
            # هر بار فقط یک بایت بخوان تا جواب دریافت شده باشد.
            async with session.get(url, timeout=timeout) as resp:
                # حتی اگر status != 200 هم، پاسخ به شبکه برگشته؛ خواندن یک بایت کافیست
                await resp.content.read(1)
        except Exception:
            # اگر خطا اتفاق افتاد، ثبت یک مقدار بلند (تا در محاسبه min بیاد دور از بالا در نظر گرفته شود)
            # میتونی این خط رو به `continue` تغییر بدی تا نمونه‌های خطادار نادیده گرفته بشن
            results.append(float("inf"))
            continue
        end = time.perf_counter()
        ms = (end - start) * 1000.0
        results.append(ms)
        # کمی خواب کوتاه بده تا از rate-limit یا throttling جلوگیری کنی
        await asyncio.sleep(0.05)

    # فیلتر مقادیر infinite (خطاها)
    numeric = [r for r in results if r != float("inf")]
    if not numeric:
        return {'samples': results, 'min': None, 'mean': None, 'median': None}

    # محاسبات آماری
    mn = int(min(numeric))
    mean = int(statistics.mean(numeric))
    median = int(statistics.median(numeric))

    # برگردون تمامی نمونه‌ها و آماره‌ها
    return {'samples': [round(x, 2) if x != float("inf") else None for x in results],
            'min': mn, 'mean': mean, 'median': median}
#M
@bot.on_message()
async def ping(message):
    if not message.text :
        return
    if not message.text in ['🏓 پینگ','ping', '/ping', 'پینگ']:
        return
    if not message.user.id in admins:
        return
    adminid = message.user.id
    if admins[adminid]['ping']:
        sent = await message.reply("⏳ در حال اندازه‌گیری پینگ (چند نمونه)...")

    # بزن نمونه‌ها رو بگیر (مثلا 6 نمونه)
        stats = await real_ping_samples(bot.token, samples=6, timeout=4.0)

        if stats['min'] is None:
            await bot.edit_message(chat_id=sent.chat.id, message_id=sent.id,
                               text="❌ خطا در اندازه‌گیری پینگ — سرور پاسخ نداد.")
            return

    # نمایش: مقدار min (نماینده‌ی بهترین حالت) و mean و لیست نمونه‌ها
        text = (f"🏓 Pong!\n"
            f"min: {stats['min']} ms\n"
            f"mean: {stats['mean']} ms\n"
            f"median: {stats['median']} ms\n"
            f"samples: {stats['samples']}")
        await bot.edit_message(chat_id=sent.chat.id, message_id=sent.id, text=text)

@bot.on_message()
async def deleteadmin(message):
    if not message.text :
        return
    if not message.text == 'چت ایدی':
        return
    if not message.user.id in admins:#مربوط به دیتابیس موقت #M
        return
    await message.reply(f'{message.chat.id}')
#پنل اصلی ربات
#M
async def mainpannel(message):
    btn6 = pyrobale.ReplyKeyboardMarkup()
    btn6.add_button('☯️ انجمن هوشمند')
    btn6.add_button('🎬 ادمین هوشمند')
    btn6.add_row()
    btn6.add_button('⚙️ راهنمای ربات')     
    btn6.add_button('☎️ پشتیبانی')
    btn6.add_row()
    btn6.add_button('💻 سازندگان')
    btn6.add_button('⚜️ درباره ما')
    if message.user.id in admins:#مربوط به دیتابیس موقت #M
        btn6.add_row()
        btn6.add_button('🗃 پنل مدیریت')
    return btn6


def get_data_from_id(uid):
    url = "https://ble.ir/" + uid
    req = requests.get(url).text
    if """<p class="__404_title__lxIKL">گفتگوی مورد نظر وجود ندارد.</p>""" in req:
        return {"status": "error", "error": "not found"}
    else:
        soup = bs4.BeautifulSoup(req, "html.parser")
        avatar_class = "Avatar_img___C2_3"
        description_class = "Profile_description__YTAr_"
        name_class = "Profile_name__pQglx"
        json_script_id = "__NEXT_DATA__"
        try:
            avatar = soup.find("img", class_=avatar_class)["src"]
        except:
            avatar = None
        try:
            description = soup.find("div", class_=description_class).text
        except:
            description = None
        try:
            name = soup.find("h1", class_=name_class).text
        except:
            name = None
        try:
            json_script = soup.find("script", id=json_script_id).text
        except:
            json_script = None
        try:
            json_data = json.loads(json_script)
        except:
            json_data = {}
        try:
            is_bot = json_data["props"]["pageProps"]["user"]["isBot"]
        except:
            is_bot = False
        try:
            try:
                is_verified = json_data["props"]["pageProps"]["user"]["isVerified"]
            except:
                is_verified = json_data["props"]["pageProps"]["group"]["isVerified"]
        except:
            is_verified = False
        try:
            is_private = True
            if json_data["props"]["pageProps"]["user"] == None:
                is_private = False
        except:
            is_private = False
        try:
            members = json_data["props"]["pageProps"]["group"]["members"]
        except:
            members = None
        try:
            last_message = json_data["props"]["pageProps"]["messages"][-1]["message"]["documentMessage"]["caption"]["text"].replace(
                "&zwnj;", "")
        except:
            try:
                last_message = json_data["props"]["pageProps"]["messages"][-1]["message"]["textMessage"]["text"].replace(
                    "&zwnj;", "")
            except:
                last_message = None
        try:
            user_id = json_data["props"]["pageProps"]["peer"]["id"]
        except:
            user_id = None
        try:
            username = json_data["props"]["pageProps"]["user"]["nick"]
        except:
            username = None
        return {
            "status": "success",
            "avatar": avatar,
            "description": description,
            "name": name,
            "is_bot": is_bot,
            "is_verified": is_verified,
            "is_private": is_private,
            "members": members,
            "last_message": last_message,
            "user_id": user_id,
            "username": username
        }
btn1 = InlineKeyboardMarkup()
btn1.add_button(text="بله", callback_data="A")
btn1.add_row()
btn1.add_button(text="ورود به عنوان کاربر عادی",callback_data="B")
btn2 = InlineKeyboardMarkup()
btn2.add_button(text="بله", callback_data="C")
btn2.add_button(text="خیر", callback_data="D")
btn3 = InlineKeyboardMarkup()
btn3.add_button(text="ᴷᴬᴿᴹᴬ", copy_text_button="ᴷᴬᴿᴹᴬ")
btn4 = InlineKeyboardMarkup()
btn4.add_button(text="مراجعه", url="https://ble.ir/amirk1386g")
btn5 = InlineKeyboardMarkup()
btnb = pyrobale.ReplyKeyboardMarkup()
btnb.add_button('🔙 بازگشت')
btn10=InlineKeyboardMarkup()
btn10.add_button(text='𝕊𝕌ℙℙ𝕆ℝ𝕋 ℂℍ𝔸ℕℕ𝔼𝕃 𝔻𝔸ℝ𝕄𝔸',url='https://ble.ir/join/oZ6kdqi9Ho')
btn10.add_row()
btn10.add_button(text='✅ عضو شدم',callback_data='add')
#private 
@bot.on_command("start")
async def start_command(message):
    try :    
        if message.chat.type == 'private' :    
            await message.reply('⚜️ برای استفاده از ربات ابتدا در کانال زیر عضو شوید\nعضویت اجباری در این کانال به منظور استفاده بهتر از خدمات است',reply_markup=btn10)
    except :
       return
@bot.on_message()
async def back(message):
    try:
        if not message.chat.type == 'private':
            return
        if not message.text:
            return
        if message.text == '🔙 بازگشت':
            await bot.send_message(message.chat.id,'🔄 پنل اصلی',reply_markup=await mainpannel(message))
    except:
        return
@bot.on_callback_query()
async def ty(callback:pyrobale.CallbackQuery):
  try:
    if callback.data == 'add':
      try:
        await bot.is_joined(user_id=callback.user.id,chat_id=4420558611)
        await bot.edit_message(callback.chat.id,callback.message.id,'✅ عضویت شما تایید شد.')
        await bot.send_message(callback.chat.id,text='درود به دارما بات خوش امدید',reply_markup=await mainpannel(callback))
        if True :#بجای True بزار اگه طرف کارمایی نبود و  and و اینکه ببین برای رابط کاربری بهتر یه لیست درست کن به هرکی که درخواست عضویت میده تو این قسمت رو ذخیره کنه و اگه قبلا بهش درخواست داده و طرف دوباره استارت کرد دیگه باز براش درخواست نره اینجوری قشنگتره
          await bot.send_message(callback.chat.id,text="شما عضو اتحاد کارما نیستید، آیا می‌خواهید درخواست عضویت دهید؟", reply_markup=btn1)
      except Exception as e:
        await callback.answer('‼️ هنوز در همه گپ ها و کانال ها عضو نشدی\nدوباره امتحان کن',show_alert=True) 
        print(e)
    elif callback.data == 'A' :
      await bot.edit_message(callback.chat.id, callback.message.id, "درخواست شما با موفقیت ثبت شد")
      await bot.send_message(chat_id=5001951031, text=f"{callback.user.id}\n@{callback.user.username}\n\nمیخواهد به کارما بپیوندد ایا اجازه میدهید؟")
    elif callback.data ==  'B' :
      await bot.edit_message( callback.chat.id, callback.message.id, 'اشکالی نداره اگه نظرت عوض شد میتونی از بخش درباره ما دوباره اقدام کنی❤️')
      
      #ایدی شخص به عنوان کاربر عادی ثبت بشه

  except:
     return
@bot.on_message()
async def addkarma(message):
  try:
    if message.chat.id ==5001951031 :
      replyed_message = message.reply_to_message
      if replyed_message.text :
        if  message.text == 'بله':
          user_id = replyed_message.text[:10]
          user_username = replyed_message.text[10:-42]                
          await bot.send_message(chat_id=user_id, text='تبریک شما به کارما پیوستید.\n لطفا تگ زیر را بر روی اسمتان بگذارید.', reply_markup=btn3)
          await replyed_message.delete()
          await message.delete()
          #اینجا طرفو ثبت کن به عنوان کارمایی و اگه قبلا به عنوان کاربر عادی ثبت شده بود حذفش کنه از اونجا
          await message.chat.send_message(f'{user_id}\n{user_username}\nبه کارما پیوست')
        elif message.text == 'خیر':
            user_id = replyed_message.text[:10]
            user_username = replyed_message.text[10:-42]  
            await bot.send_message(chat_id=user_id, text="متاسفانه مجوز شما برای ورود به اتحاد کارما تایید نشد، برای اطلاعات کامل به @amirk1386g مراجعه کنید.\n ولی شما همچنان میتوانید از ربات استفاده کنید.", reply_markup=btn4)
            await bot.send_message(chat_id=user_id, text='خوش اومدی', reply_markup=await mainpannel(message))
            await replyed_message.delete()
            await message.delete()
            await message.chat.send_message(f'{user_id}\n{user_username}\درخواستش رد شد')
  except:
     return                

@bot.on_message(equals('☯️ انجمن هوشمند'))
async def anjoman(message):
    if message.chat.type == 'private':
        await message.reply('به زودی')


           

#support  
@bot.on_message()
async def support(message):
    if message.text == '☎️ پشتیبانی':
        if message.chat.type == 'private' :
            global btn8_call_back
            global chatid
            global userid
            global username
            global firstname
            userid = message.user.id
            chatid = message.chat.id
            username=message.user.username
            firstname=message.user.first_name
            btn7 = InlineKeyboardMarkup()
            btn7.add_button(text='📣 کانال پشتیبانی', url="http://ble.ir/join/oZ6kdqi9Ho")
            btn7.add_row()
            btn7.add_button(text='📢 گپ پشتیبانی', url="https://ble.ir/join/9Gxs8tVmcV")
            btn7.add_row()
            btn7.add_button(text='☎️ ارتباط با پشتیبانی', callback_data='support')
            btn7.add_row()
            btn7.add_button(text='🔙 بازگشت',callback_data='backhome')
            btn8_call_back = await message.reply('به بخش پشتیبانی ربات خوش امدید', reply_markup=btnb)
            await bot.edit_message(btn8_call_back.chat.id,btn8_call_back.id,'به بخش پشتیبانی ربات خوش امدید', reply_markup=btn7)
@bot.on_callback_query()
async def support1(message1):
    global m
    if message1.data =='support':
        
        await bot.edit_message(btn8_call_back.chat.id ,btn8_call_back.id ,'☎️ لطفا سوال خود را مطرح کنید❕️')
        def check(m: pyrobale.Message):
            return m.chat.id == chatid and userid == m.user.id and bool(m.text)
        global ms2
        ms = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, check=check)
        ms2 =await bot.send_message(chat_id='5627681451',text=f'سوال کاربر [{firstname}](https://ble.ir/{username})\n {ms.text}\n{ms.id}')
        m  = ms2.text

        if ms :
            await bot.send_message(chat_id=chatid , text="✅️سوال شما برای تیم پشتیبانی ارسال شد.\nپس از دریافت پاسخ جواب ان برای شما ارسال میشود.")
q = []
@bot.on_message()
async def support2(message):
    try :
        if message.chat.id ==5627681451 :
            replyed_messge = message.reply_to_message
            if replyed_messge.text == m :
                if m not in q:
                    await bot.send_message(chat_id=chatid , text=f'جواب سوال شما:\n{message.text}')
                    await message.reply('جواب شما با موفقیت ارسال شد')
                    q.append(m)
                elif m in q:
                    await message.reply('قبلا یک بار به این پیام جواب داده اید!')
    except:
        return

@bot.on_message()
async def s(message):
    if not message.text:
        return
    if message.text == '💻 سازندگان':
        text = '''*💻 سازندگان [DΛЯMΛ](https://ble.ir/DARMABOT) :

برنامه نویسان اصلی:
● [امیرحسین](uid:1688651588)*
سازنده اصلی ربات
*● [پارسا](uid:241408790)*
سازنده اصلی دیتابیس ربات

*کسانی که در این راه بیشترین همراهی رو داشتن:
● [علی صفامنش](uid:1565989244)
● [مهدی](uid:2020625583)

حامی پروژه
● [امیر کیجی](uid:1116325620)*

✏️ *قدرت گرفته از [پایروبله](https://pyrobale.ir)*'''
        btn =InlineKeyboardMarkup()
        btn.add_button(text='🔙 بازگشت',callback_data='backhome')
        x = await bot.send_message(message.chat.id,text,reply_markup=btnb)
        await bot.edit_message(x.chat.id,x.id,text,reply_markup=btn)
#info we
@bot.on_message()
async def infowe(message):
    text = (
    "[✧𝕜ꪖ𝕣ꪑꪖ ꪊꪀⅈꪮꪀ༻](ble.ir/join/J2V2zs9Hjn)\n\n"
    "هیچکس نمیدونه از کجا شروع شد\n"
    "ولی امروزه همه حسش میکنن...\n\n"
    "☯‌ کارما؛ جایی که قدرت، امنیت و هوش در یک مدار هم‌راستا می‌چرخند.\n"
    "در دل پلتفرم بله، کارما یک اکوسیستم مالی و ارتباطی چندوجهی ساخته که با اتحادیه‌ای بیش از ۲۰۰ هزار عضو فعال، به یک جریان قدرتمند و منسجم تبدیل شده.\n"
    "اینجا فقط یک سیستم نیست؛ اینجا یک تمدن مجازیست.\n"
    "🤖‌ قلب تپنده این جهان، ربات اختصاصی و چندوجهی کارماست: DΛЯMΛ\n"
    "DΛЯMΛ فقط یک ربات نیست؛ یک فرمانده هوشمند است.\n"
    "- مدیریت گپ‌ها با دقت و انعطاف\n"
    "- کنترل و تنظیم کانال‌ها با قدرت و ظرافت\n"
    "- اتصال امن به کنوانسیون مالی کارما برای تراکنش‌های سریع و شفاف\n"
    "🧠‌ تیم کارما، متشکل از اتاق‌های فکر خلاق و متخصصان فنی سطح بالا، "
    "با پشتوانه‌ای عمیق و ذهن‌هایی تیز، ستون‌های این سیستم رو بنا کردن.\n"
    "این تیم نه فقط می‌سازه بلکه آینده رو طراحی می‌کنه.\n"
    "🛡‌ واسطه‌های معتبر و تاییدشده، گسترده‌های داخلی و خوش‌قیمت، "
    "حلقه اتصال شما به دنیای معاملات امن و مطمئن هستند؛ "
    "بدون واسطه‌های خاکستری، بدون ریسک‌های پنهان.\n"
    "⚜‌ کارما یعنی تعادل بین قدرت و اخلاق، بین سرعت و امنیت.\n"
    "اگر دنبال سیستمی هستی که هم‌زمان هوشمند، امن و خلاق باشه، "
    "کارما انتخابیه که از انتخاب فراتر می‌ره."
)
    if message.chat.type == 'private':
        if message.text == '⚜️ درباره ما' :
            btn9 = InlineKeyboardMarkup()
            btn9.add_button(text='☯️ نقد و انتقادات', callback_data='naghd')
            btn9.add_row()
            btn9.add_button(text='☯️ ارتباط با مدیریت', url='https://ble.ir/amirk1386g')
            if True:#اگه طرف عضو کارما نبود 
               btn9.add_row()
               btn9.add_button(text='☯️ عضویت در کارما',callback_data='joinkarman')
            else:
               btn9.add_row()
               btn9.add_button(text='☯️ خروج از کارما',callback_data='leftkarman')            
            btn9.add_row()
            btn9.add_button(text='🔙 بازگشت',callback_data='backhome')
            x = await message.reply(text,reply_markup=btnb)
            await bot.edit_message(x.chat.id,x.id,text,reply_markup=btn9)
@bot.on_callback_query()
async def infowe1(message):
    if message.data == 'naghd':
        await bot.edit_message(message.chat.id ,message.message.id ,'☎️ لطفا انتقاد خود را مطرح کنید❕️')
        def check(m: pyrobale.Message):
            return m.chat.id == message.chat.id and message.user.id == m.user.id and bool(m.text)
        ms1 = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, check=check)
        await bot.send_message(chat_id='4575217741',text=f'انتقاد کاربر [{message.user.first_name}](https://ble.ir/{message.user.username}) :\n{ms1.text}')
        if ms1 :
            await bot.send_message(chat_id=message.chat.id , text="✅️ انتقاد شما برای تیم پشتیبانی ارسال شد.")
    elif message.data == 'joinkarman':
      await bot.edit_message(message.chat.id,message.message.id,text='درخواست شما ثبت شد.')
      await bot.send_message(chat_id=5001951031, text=f"{message.user.id}\n@{message.user.username}\n\nمیخواهد به کارما بپیوندد ایا اجازه میدهید؟")
    elif message.data == 'leftkarma':
      await bot.edit_message(message.chat.id,message.message.id,text='درخواست شما ثبت شد.\nشما از اتحادیه خارج شدید')
      await bot.send_message(chat_id=5001951031, text=f"{message.user.id}\n@{message.user.username}\n\nاز کارما خارج شد.")
      #اینجا کاربرو به عنوان کاربر عادی ثبت کن و لیست کارمایی ها درش بیار
#help
@bot.on_message()
async def help(message):
    if message.chat.type == 'private':
        if message.text == '⚙️ راهنمای ربات':
          await message.reply('⚠️درحال تکمیل شدن')

# دیتابیس موقت
user_db = {}
active_sessions = {}
channel_activations = {}
post_schedules = {}
# -------------------- کمک‌کننده‌ها --------------------

def get_channel_info(username: str):
    try:
        res = get_data_from_id(username)
        if res.get("status") == "success":
            return {
                "id": res.get("user_id"),
                "name": res.get("name"),
                "username": username,
                "bio": res.get("description") or "",
                "added_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "total_posts": 0,
                "scheduled_posts": [],
                "pending_posts": 0
            }
    except:
        return None

def extract_file_id(media):
    if not media:
        return None
    if isinstance(media, list):
        item = media[-1]
    else:
        item = media
    if isinstance(item, dict):
        return item.get("file_id") or item.get("fileId")
    return getattr(item, "file_id", None)

def get_user_channels(user_id):
    if user_id not in user_db:
        user_db[user_id] = {"has_signature": False, "channels": [], "chat_id": None, "main_message_id": None}
    return user_db[user_id]["channels"]

def can_add_more_channels(user_id):
    if user_id not in user_db:
        return True
    user_data = user_db[user_id]
    max_channels = 5 if user_data["has_signature"] else 1
    return len(user_data["channels"]) < max_channels

def get_daily_post_limit(user_id):
    if user_id not in user_db:
        return 10
    return 50 if user_db[user_id]["has_signature"] else 10

def is_channel_already_active(channel_id):
    return channel_id in channel_activations

def is_channel_already_added(user_id, channel_id):
    if user_id not in user_db:
        return False
    user_channels = user_db[user_id]["channels"]
    for channel in user_channels:
        if channel["id"] == channel_id:
            return True
    return False

# -------------------- شروع --------------------

@bot.on_message()
async def first_admin(message):
    if message.text == '🎬 ادمین هوشمند':
        x = False
        await start_admin(message,x)
async def start_admin(message: pyrobale.Message,message_id):
    if message.chat.type != "private":
        return
    chat_id = message.chat.id
    user_id = message.user.id
    if user_id not in user_db:
        user_db[user_id] = {
            "has_signature": False, 
            "channels": [], 
            "chat_id": message.chat.id,
            "main_message_id": None
        }
        
    else:
        user_db[user_id]["chat_id"] = message.chat.id
    text = (
    "🎯 ادمین هوشمند | موتور محرک رشد کسب‌وکار شما\n"
    "با ادمین هوشمند، مدیریت کانال و گروه بله رو به سطحی تازه ببرید:\n"
    "🔹 پست‌گذاری خودکار و هدفمند\n"
    "بر اساس زمان‌بندی\n"
    "🔹 مدیریت کامل گپ با ابزارهای نوین\n"
    "🔹 سفارشی‌سازی برای گپ و چنل شما\n"
    "با طراحی اختصاصی\n"
    "📈 همه چیز آماده‌ست تا کسب‌وکار شما بدرخشه فقط کافیه فعالش کنید"
)
    btn = InlineKeyboardMarkup()
    btn.add_button('☯️ مدریت گروه',callback_data='admingp')
    btn.add_row()
    btn.add_button("☯️ مدیریت کانال", callback_data="adminch")
    btn.add_row()
    btn.add_button(text='🔙 بازگشت',callback_data='backhome')
    if message_id :
        await bot.edit_message(chat_id,message_id,text,btn)
        
    else:
        x = await bot.send_message(chat_id=chat_id,text=text,reply_markup=btnb)
        await bot.edit_message(x.chat.id,x.id,text,reply_markup=btn)

async def show_main_panel(user_id):
    user_data = user_db[user_id]
    channels = user_data["channels"]
    
    signature_status = "✅ فعال" if user_data["has_signature"] else "❌ غیرفعال"
    post_limit = get_daily_post_limit(user_id)
    channel_count = len(channels)
    max_channels = 5 if user_data["has_signature"] else 1
    
    pending_posts = sum(channel.get('pending_posts', 0) for channel in channels)
    
    info_text = (
        f"🏠 **پنل مدیریت کانال‌ها**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 **وضعیت امضا:** {signature_status}\n"
        f"🔸 **محدودیت پست:** {post_limit} پست روزانه\n"
        f"🔸 **کانال‌های فعال:** {channel_count}/{max_channels}\n"
        f"🔸 **پست‌های در انتظار:** {pending_posts}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    btn = InlineKeyboardMarkup()
    if user_data["has_signature"]:
        btn.add_button("🔕 غیرفعال کردن امضا", callback_data="deactivate_signature")
    else:
        btn.add_button("✅ فعال‌سازی امضا", callback_data="activate_signature")
    btn.add_row()
    btn.add_button("📺 افزودن کانال", callback_data="add_channel")
    
    if channels:
        btn.add_row()
        for i, channel in enumerate(channels[:3]):
            channel_name = channel['name'][:15] + "..." if len(channel['name']) > 15 else channel['name']
            btn.add_button(f"📢 {channel_name}", callback_data=f"channel_{i}")
            btn.add_row()
    btn.add_row()
    btn.add_button(text='🔙 بازگشت',callback_data='backhome1')
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id].get("main_message_id")
    if message_id:
        await bot.edit_message(chat_id=chat_id, message_id=message_id, text=info_text,reply_markup=btn)
    else:
        msg = await bot.send_message(chat_id, info_text, reply_markup=btn)
        user_db[user_id]["main_message_id"] = msg.id

# -------------------- افزودن کانال --------------------

async def add_channel(user_id):
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id]["main_message_id"]
    # ارسال پیام جدید برای گرفتن آیدی کانال
    await bot.edit_message(chat_id,message_id, "🔹 لطفاً آیدی کانال خود را ارسال کنید (با @ آغاز شود):")
    
    def check_username(m: pyrobale.Message):
        return m.chat.id == chat_id and m.user.id == user_id and m.text
    
    try:
        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_username)
        username = msg.text.strip()
        
        if not username.startswith('@'):
            await bot.send_message(chat_id, "❌ آیدی باید با @ شروع شود.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)

            return
        
        channel_info = get_channel_info(username[1:])
        if not channel_info:
            await bot.send_message(chat_id, "❌ کانال یافت نشد.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        
        if is_channel_already_added(user_id, channel_info["id"]):
            await bot.send_message(chat_id, f"❌ کانال **{channel_info['name']}** در لیست کانال‌های شما وجود دارد.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        
        if is_channel_already_active(channel_info["id"]):
            await bot.send_message(chat_id, 
                f"❌ این کانال قبلاً توسط کاربر دیگری ثبت شده است.\n\n"
                f"🔸 **کانال:** {channel_info['name']}\n"
                f"🔸 **آیدی:** @{channel_info['username']}\n\n"
                f"⚠️ هر کانال فقط می‌تواند یکبار در ربات ثبت شود."
            )
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        
        # ارسال پیام جدید برای تأیید اطلاعات کانال
        info_text = (
            f"📋 **اطلاعات کانال**\n"
            f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
            f"🔸 **نام:** {channel_info['name']}\n"
            f"🔸 **آیدی:** @{channel_info['username']}\n"
            f"🔸 **آیدی عددی:** {channel_info['id']}\n"
            f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
            f"آیا این کانال متعلق به شماست؟"
        )
        
        btn = InlineKeyboardMarkup()
        btn.add_button("✅ تایید و ادامه", callback_data=f"confirm_channel_{username}")
        btn.add_button("❌ انصراف", callback_data="cancel_channel")
        
        # ارسال پیام جدید برای تأیید
        msg1 = await bot.send_message(chat_id, info_text, reply_markup=btn)
        user_db[user_id]["main_message_id"] = msg1.id
    except asyncio.TimeoutError:
        await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)

async def verify_channel_admin(user_id, username):
    chat_id = user_db[user_id]["chat_id"]
    channel_info = get_channel_info(username)
    
    if not channel_info:
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "❌ خطا در دریافت اطلاعات کانال.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)
        return
    
    channel_id = channel_info["id"]
    
    try:
        bot_admin = await bot.is_user_admin(channel_id, bot.me.id)
        if not bot_admin:
            message_id = user_db[user_id]["main_message_id"]
            await bot.edit_message(chat_id,message_id, "❌ لطفاً ابتدا ربات را در کانال ادمین کنید.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
    except:
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "❌ ربات در کانال عضو نیست.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)
        return
    
    try:
        user_admin = await bot.is_user_admin(channel_id, user_id)
        if not user_admin:
            message_id = user_db[user_id]["main_message_id"]
            await bot.edit_message(chat_id,message_id, "❌ شما ادمین این کانال نیستید.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
    except:
        message_id = user_db[user_id]["main_message_id"]
        await bot.send_message(chat_id,message_id, "❌ شما در این کانال عضو نیستید.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)
        return
    
    channel_activations[channel_id] = user_id
    user_db[user_id]["channels"].append(channel_info)
    message_id = user_db[user_id]["main_message_id"]
    await bot.edit_message(chat_id,message_id, f"✅ کانال **{channel_info['name']}** با موفقیت اضافه شد.")
    user_db[user_id]["main_message_id"] = False
    await show_main_panel(user_id)

# -------------------- کال‌بک‌ها --------------------

@bot.on_callback_query()
async def handle_callback(call: pyrobale.CallbackQuery):
    user_id = call.user.id
    chat_id = call.message.chat.id
    
    if call.data == 'admingp':
       await call.answer('⚠️ درحال تکمیل شدن ',show_alert=True)
    elif call.data == "adminch":
        user_db[user_id]["main_message_id"] = call.message.id
        await show_main_panel(user_id)
        if user_id not in user_db:
            user_db[user_id] = {"has_signature": False, "channels": [], "chat_id": chat_id, "main_message_id": call.message.id}
        else:
            user_db[user_id]["chat_id"] = chat_id
            user_db[user_id]["main_message_id"] = call.message.id
    elif call.data == 'backhome':
        await bot.edit_message(call.chat.id,call.message.id,'🔚 پنل بسته شد.')
        await bot.send_message(call.chat.id,'🔄 پنل اصلی',reply_markup=await mainpannel(call))
    elif call.data == 'backhome1':  
        x= call.message.id  
        await start_admin(call,x)
    elif call.data == "activate_signature":
        await activate_signature(user_id)
    
    elif call.data == "deactivate_signature":
        await deactivate_signature(user_id)
    
    elif call.data == "add_channel":
        if not can_add_more_channels(user_id):
            user_data = user_db[user_id]
            max_channels = 5 if user_data["has_signature"] else 1
            await call.answer(text=f"❌ شما نمی‌توانید بیش از {max_channels} کانال اضافه کنید.",show_alert=True)
            return
        await add_channel(user_id)

    elif call.data.startswith("channel_"):
        channel_index = int(call.data.split("_")[1])
        await show_channel_settings(user_id, channel_index)
    
    elif call.data == "back_to_main":
        await show_main_panel(user_id)
    
    elif call.data.startswith("send_post_"):
        channel_index = int(call.data.split("_")[2])
        await start_post_process(user_id, channel_index)
    
    elif call.data.startswith("stats_"):
        channel_index = int(call.data.split("_")[1])
        await show_channel_stats(user_id, channel_index)
    
    elif call.data.startswith("delete_"):
        channel_index = int(call.data.split("_")[1])
        await delete_channel(user_id, channel_index)
    
    elif call.data.startswith("confirm_channel_"):
        username = call.data.replace("confirm_channel_", "")
        await verify_channel_admin(user_id, username[1:])
    
    elif call.data == "cancel_channel":
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "❌ افزودن کانال لغو شد.")
        await asyncio.sleep(1)
        await show_main_panel(user_id)
    
    elif call.data == "confirm_signature":
        user_db[user_id]["has_signature"] = True
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "✅ امضای [DΛЯMΛ](https://ble.ir/DARMABOT) با موفقیت فعال شد!")
        await asyncio.sleep(1)
        await show_main_panel(user_id)
    
    elif call.data == "cancel_signature":
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "❌ فعال‌سازی امضا لغو شد.")
        await asyncio.sleep(1)
        await show_main_panel(user_id)
    
    elif call.data == "confirm_deactivate":
        user_db[user_id]["has_signature"] = False
        if len(user_db[user_id]["channels"]) > 1:
            user_db[user_id]["channels"] = user_db[user_id]["channels"][:1]
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "🔕 امضا با موفقیت غیرفعال شد.")
        await asyncio.sleep(1)
        await show_main_panel(user_id)
    
    elif call.data == "cancel_deactivate":
        message_id = user_db[user_id]["main_message_id"]
        await bot.edit_message(chat_id,message_id, "✅ امضا همچنان فعال باقی ماند.")
        await asyncio.sleep(1)
        await show_main_panel(user_id)
    
    elif call.data.startswith("confirm_delete_"):
        channel_index = int(call.data.split("_")[2])
        channel = user_db[user_id]["channels"][channel_index]
        
        if channel["id"] in channel_activations:
            del channel_activations[channel["id"]]
            
        del user_db[user_id]["channels"][channel_index]
        await bot.send_message(chat_id, f"✅ کانال **{channel['name']}** با موفقیت حذف شد.")
        await show_main_panel(user_id)
    
    elif call.data == "cancel_post":
        if user_id in active_sessions:
            del active_sessions[user_id]
        await bot.send_message(chat_id, "❌ ارسال پست لغو شد.")
        await show_main_panel(user_id)
# -------------------- مدیریت امضا --------------------

async def activate_signature(user_id):
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id]["main_message_id"]
    
    text = (
        "✨ *فعال‌سازی امضای [DΛЯMΛ](https://ble.ir/DARMABOT)*\n"
        "▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        "🔹 **مزایای فعال‌سازی امضا:**\n"
        "• ✅ امکان افزودن تا ۵ کانال\n"
        "• ✅ ۵۰ پست روزانه در هر کانال\n"
        "• ✨ امضای [DΛЯMΛ](https://ble.ir/DARMABOT) به پست‌ها اضافه می‌شود\n"
        "▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        "آیا مایل به فعال‌سازی هستید؟"
    )
    
    btn = InlineKeyboardMarkup()
    btn.add_button("✅ تایید و فعال‌سازی", callback_data="confirm_signature")
    btn.add_button("❌ انصراف", callback_data="cancel_signature")
    
    await bot.edit_message(chat_id, message_id, text, reply_markup=btn)

async def deactivate_signature(user_id):
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id]["main_message_id"]
    
    text = (
        "🔕 **غیرفعال کردن امضا**\n"
        "▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        "⚠️ **تاثیر غیرفعال‌سازی:**\n"
        "• ❌ فقط ۱ کانال مجاز خواهید داشت\n"
        "• ❌ فقط ۱۰ پست روزانه\n"
        "• 🔕 امضا از پست‌ها حذف می‌شود\n"
        "▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        "آیا مطمئن هستید؟"
    )
    
    btn = InlineKeyboardMarkup()
    btn.add_button("✅ تایید", callback_data="confirm_deactivate")
    btn.add_button("❌ انصراف", callback_data="cancel_deactivate")
    
    await bot.edit_message(chat_id, message_id, text, reply_markup=btn)

# -------------------- ادامه توابع (لیست کانال‌ها، تنظیمات، آمار، حذف) --------------------
async def show_channel_settings(user_id, channel_index):
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id]["main_message_id"]
    
    channel = user_db[user_id]["channels"][channel_index]
    post_limit = get_daily_post_limit(user_id)
    used_posts = channel.get('total_posts', 0)
    pending_posts = channel.get('pending_posts', 0)
    remaining = post_limit - used_posts
    
    text = (
        f"⚙️ **تنظیمات کانال**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 **نام:** {channel['name']}\n"
        f"🔸 **آیدی:** @{channel['username']}\n"
        f"🔸 **محدودیت:** {post_limit} پست روزانه\n"
        f"🔸 **پست‌های ارسالی:** {used_posts}\n"
        f"🔸 **پست‌های در انتظار:** {pending_posts}\n"
        f"🔸 **پست‌های باقی‌مانده:** {remaining}\n"
        f"🔸 **اضافه شده:** {channel['added_date']}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    btn = InlineKeyboardMarkup()
    btn.add_button("📤 ارسال پست جدید", callback_data=f"send_post_{channel_index}")
    btn.add_button("📊 آمار کامل", callback_data=f"stats_{channel_index}")
    btn.add_row()
    btn.add_button("❌ حذف کانال", callback_data=f"delete_{channel_index}")
    btn.add_row()
    btn.add_button("🔙 بازگشت", callback_data="back_to_main")
    
    await bot.edit_message(chat_id, message_id, text,reply_markup=btn)
    

async def show_channel_stats(user_id, channel_index):
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id]["main_message_id"]
    
    channel = user_db[user_id]["channels"][channel_index]
    post_limit = get_daily_post_limit(user_id)
    used_posts = channel.get('total_posts', 0)
    pending_posts = channel.get('pending_posts', 0)
    remaining = post_limit - used_posts
    
    text = (
        f"📊 **آمار کامل کانال**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 **کانال:** {channel['name']}\n"
        f"🔸 **آیدی:** @{channel['username']}\n"
        f"🔸 **تاریخ عضویت:** {channel['added_date']}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"📈 **آمار پست‌ها:**\n"
        f"• 🔸 ارسال شده: {used_posts}\n"
        f"• 🔸 در انتظار: {pending_posts}\n"
        f"• 🔸 محدودیت: {post_limit}\n"
        f"• 🔸 باقی‌مانده: {remaining}\n"
        f"• 🔸 زمان‌بندی شده: {len(channel.get('scheduled_posts', []))}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    btn = InlineKeyboardMarkup()
    btn.add_button("🔙 بازگشت به تنظیمات", callback_data=f"channel_{channel_index}")
    
    await bot.edit_message(chat_id, message_id, text,btn)
    

async def delete_channel(user_id, channel_index):
    chat_id = user_db[user_id]["chat_id"]
    message_id = user_db[user_id]["main_message_id"]
    
    channel = user_db[user_id]["channels"][channel_index]
    
    text = (
        f"❌ **حذف کانال**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"⚠️ **هشدار:**\n"
        f"آیا مطمئن هستید که می‌خواهید کانال زیر را حذف کنید؟\n\n"
        f"🔸 **{channel['name']}**\n"
        f"🔸 @{channel['username']}\n\n"
        f"✅ با تایید این عمل، تمام پست‌های زمان‌بندی شده لغو خواهند شد.\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    btn = InlineKeyboardMarkup()
    btn.add_button("✅ تایید و حذف", callback_data=f"confirm_delete_{channel_index}")
    btn.add_button("❌ انصراف", callback_data=f"channel_{channel_index}")
    
    await bot.edit_message(chat_id, message_id, text,btn)
    
# -------------------- ارسال پست --------------------

async def start_post_process(user_id, channel_index):
    chat_id = user_db[user_id]["chat_id"]
    
    active_sessions[user_id] = {
        "current_channel": channel_index,
        "step": "caption"
    }
    message_id = user_db[user_id]["main_message_id"]
    # ارسال پیام جدید برای گرفتن کپشن
    await bot.edit_message(chat_id,message_id,
        f"📝 *مرحله ۱ از ۴ - تنظیم کپشن*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"لطفاً کپشن مشترک تمام پست ها را ارسال کنید:\n\n"
        f"💡 *راهنما:*\n"
        f"• برای پست بدون کپشن /skip ارسال کنید\n"
        f"• کپشن به پست‌های رسانه‌ای اضافه می‌شود\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    def check_caption(m: pyrobale.Message):
        return m.chat.id == chat_id and m.user.id == user_id and m.text
    
    try:
        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_caption)
        
        caption = ""
        if msg.text and msg.text != "/skip":
            caption = msg.text
        
        active_sessions[user_id]["caption"] = caption
        
        # ارسال پیام جدید برای گرفتن تعداد پست‌ها
        await ask_post_count(user_id)
        
    except asyncio.TimeoutError:
        await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)

async def ask_post_count(user_id):
    chat_id = user_db[user_id]["chat_id"]
    
    post_limit = get_daily_post_limit(user_id)
    channel_index = active_sessions[user_id]["current_channel"]
    channel = user_db[user_id]["channels"][channel_index]
    used_posts = channel.get('total_posts', 0)
    remaining = post_limit - used_posts
    
    # ارسال پیام جدید برای گرفتن تعداد پست‌ها
    await bot.send_message(chat_id,
        f"📦 **مرحله ۲ از ۴ - تعداد پست‌ها**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 **کانال:** {channel['name']}\n"
        f"🔸 **پست‌های استفاده شده:** {used_posts}\n"
        f"🔸 **پست‌های باقی‌مانده:** {remaining}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"تعداد پست‌هایی که می‌خواهید ارسال کنید را وارد کنید:"
    )
    
    def check_count(m: pyrobale.Message):
        return (m.chat.id == chat_id and 
                m.user.id == user_id and 
                m.text)
    
    try:
        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_count)
        try:
            count = int(msg.text)
        except:
            await bot.send_message(chat_id, "❌ .لطفا یک عدد وارد کنید")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        if not count > 0 :
            await bot.send_message(chat_id, "❌ عدد وارد شده باید بیشتر از 0 باشد.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        if not count <= remaining:
            await bot.send_message(chat_id, f"❌ شما حداکثر {remaining} پست میتوانید بارگذاری کنید.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        active_sessions[user_id]["post_count"] = count
        
        # ارسال پیام جدید برای گرفتن فاصله پست‌ها
        await ask_post_interval(user_id)
        
    except asyncio.TimeoutError:
        await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)

async def ask_post_interval(user_id):
    chat_id = user_db[user_id]["chat_id"]
    count = active_sessions[user_id]["post_count"]
    
    if count == 1:
        active_sessions[user_id]["interval"] = 0
        await bot.send_message(chat_id, "✅ فاصله بین پست‌ها: 0 دقیقه (پست تکی)")
        await asyncio.sleep(1)
        await ask_start_time(user_id)
        return
    
    # ارسال پیام جدید برای گرفتن فاصله پست‌ها
    await bot.send_message(chat_id,
        f"⏳ *مرحله ۳ از ۴ - فاصله بین پست‌ها*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 *تعداد پست‌ها:* {count}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"فاصله بین پست‌ها را به دقیقه وارد کنید:\n\n"
        f"💡 *پیشنهاد:*\n"
        f"• برای محتوا: ۳۰-۶۰ دقیقه\n"
        f"• برای تبلیغات: ۱۲۰-۱۸۰ دقیقه\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    def check_interval(m: pyrobale.Message):
        return (m.chat.id == chat_id and 
                m.user.id == user_id and 
                m.text.isdigit())
    
    try:
        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_interval)
        try:
            interval = int(msg.text)

        except:
            await bot.send_message(chat_id, "❌ .لطفا یک عدد وارد کنید")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return
        
        active_sessions[user_id]["interval"] = interval
        
        # ارسال پیام جدید برای گرفتن زمان شروع
        await ask_start_time(user_id)
        
    except asyncio.TimeoutError:
        await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)

async def ask_start_time(user_id):
    chat_id = user_db[user_id]["chat_id"]
    
    # ارسال پیام جدید برای گرفتن زمان شروع
    await bot.send_message(chat_id,
        f"⏰ **مرحله ۴ از ۴ - زمان شروع**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"ساعت شروع پست‌گذاری را بنویسید:\n\n"
        f"📝 **فرمت:** ۱۴:۳۰\n"
        f"🕐 **زمان فعلی:** {datetime.now().strftime('%H:%M')}\n\n"
        f"💡 **نکته:**\n"
        f"اگر زمان وارد شده گذشته باشد، برای فردای همان روز در نظر گرفته می‌شود\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    def check_time(m: pyrobale.Message):
        return m.chat.id == chat_id and m.user.id == user_id and m.text
    
    try:
        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_time)
        
        try:
            h, mi = map(int, msg.text.split(":"))
            now = datetime.now()
            start_time = now.replace(hour=h, minute=mi, second=0, microsecond=0)
            if start_time <= now:
                start_time += timedelta(days=1)
            
            active_sessions[user_id]["start_time"] = start_time
            
            # ادامه فرآیند دریافت پست‌ها
            await receive_posts(user_id)
            
        except:
            await bot.send_message(chat_id, "❌ فرمت اشتباه است.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            
    except asyncio.TimeoutError:
        await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
        user_db[user_id]["main_message_id"] = False
        await show_main_panel(user_id)

async def receive_posts(user_id):
    chat_id = user_db[user_id]["chat_id"]
    
    count = active_sessions[user_id]["post_count"]
    channel_index = active_sessions[user_id]["current_channel"]
    channel = user_db[user_id]["channels"][channel_index]
    start_time = active_sessions[user_id]["start_time"]
    
    # ارسال پیام جدید برای دریافت پست‌ها
    await bot.send_message(chat_id,
        f"📨 *دریافت پست‌ها*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 *کانال:* {channel['name']}\n"
        f"🔸 *تعداد:* {count} پست\n"
        f"🔸 *زمان شروع:* {start_time.strftime('%H:%M')}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"حالا پست‌ها را یکی‌یکی ارسال کنید:\n\n"
        f"💡 **انواع پست قابل قبول:**\n"
        f"• 📝 متن\n• 🖼 عکس\n• 🎬 ویدیو\n• 🔊 صدا\n"
        f"• 📄 فایل\n• 🎵 موزیک\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
    
    posts = []
    
    for i in range(count):
        await bot.send_message(chat_id, f"*📤 پست {i+1}/{count} را ارسال کنید:*")
        
        def check_post(m: pyrobale.Message):
            return m.chat.id == chat_id and m.user.id == user_id
        
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_post)
            post = {"type": None, "file_id": None, "content": None, "caption": None}

            if msg.text:
                post["type"] = "text"
                post["content"] = msg.text
            elif msg.photo:
                post["type"] = "photo"
                post["file_id"] = extract_file_id(msg.photo)
                post["caption"] = msg.caption or ""
            elif msg.video:
                post["type"] = "video"
                post["file_id"] = extract_file_id(msg.video)
                post["caption"] = msg.caption or ""
            elif msg.audio:
                post["type"] = "audio"
                post["file_id"] = extract_file_id(msg.audio)
                post["caption"] = msg.caption or ""
            elif msg.document:
                post["type"] = "document"
                post["file_id"] = extract_file_id(msg.document)
                post["caption"] = msg.caption or ""
            elif msg.voice:
                post["type"] = "voice"
                post["file_id"] = extract_file_id(msg.voice)
                post["caption"] = msg.caption or ""
            elif msg.gif:
                post["type"] = "animation"
                post["file_id"] = extract_file_id(msg.animation)
                post["caption"] = msg.caption or ""


            posts.append(post)
            await bot.send_message(chat_id, f"✅ پست {i+1} دریافت شد.")
            
        except asyncio.TimeoutError:
            await bot.send_message(chat_id, "⏰ زمان دریافت پست به پایان رسید.")
            user_db[user_id]["main_message_id"] = False
            await show_main_panel(user_id)
            return

    active_sessions[user_id]["posts"] = posts
    await schedule_posts(user_id)

async def schedule_posts(user_id):
    chat_id = user_db[user_id]["chat_id"]
    
    session = active_sessions[user_id]
    channel_index = session["current_channel"]
    channel = user_db[user_id]["channels"][channel_index]
    
    channel["pending_posts"] = channel.get('pending_posts', 0) + len(session["posts"])
    
    scheduled_post = {
        "posts": session["posts"],
        "caption": session.get("caption", ""),
        "start_time": session["start_time"],
        "interval": session["interval"],
        "scheduled_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "user_id": user_id,
        "channel_index": channel_index
    }
    
    if "scheduled_posts" not in channel:
        channel["scheduled_posts"] = []
    channel["scheduled_posts"].append(scheduled_post)
    
    schedule_id = f"{user_id}_{channel_index}_{datetime.now().timestamp()}"
    post_schedules[schedule_id] = scheduled_post
    
    # ارسال پیام جدید برای تأیید زمان‌بندی
    await bot.send_message(chat_id,
        f"✅ **پست‌ها با موفقیت زمان‌بندی شدند**\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🔸 **کانال:** {channel['name']}\n"
        f"🔸 **تعداد پست‌ها:** {len(session['posts'])}\n"
        f"🔸 **زمان شروع:** {session['start_time'].strftime('%H:%M')}\n"
        f"🔸 **فاصله:** {session['interval']} دقیقه\n"
        f"🔸 **پست‌های در انتظار:** {channel['pending_posts']}\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"🎯 پست‌ها به‌طور خودکار در زمان مشخص شده ارسال خواهند شد."
    )
    user_db[user_id]["main_message_id"] = False
    asyncio.create_task(send_scheduled_posts(schedule_id))
    
    await asyncio.sleep(3)

async def send_scheduled_posts(schedule_id):
    if schedule_id not in post_schedules:
        return
        
    session = post_schedules[schedule_id]
    user_id = session["user_id"]
    
    if user_id not in user_db:
        return
        
    channel = user_db[user_id]["channels"][session["channel_index"]]
    channel_id = channel["id"]
    chat_id = user_db[user_id]["chat_id"]
    
    caption = session.get("caption", "")
    add_signature = user_db[user_id]["has_signature"]
    
    final_caption = caption
    if add_signature and caption:
        final_caption = caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
    elif add_signature and not caption:
        final_caption = "[DΛЯMΛ](https://ble.ir/DARMABOT)"

    start_time = session["start_time"]
    interval = session["interval"]
    
    for i, post in enumerate(session["posts"]):
        try:
            now = datetime.now()
            wait_seconds = max((start_time - now).total_seconds(), 0)
            if wait_seconds > 0:
                await asyncio.sleep(wait_seconds)

            if post["type"] == "text":
                content = post["content"] or ""
                if add_signature:
                    content += "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                await bot.send_message(chat_id=channel_id, text=content)
                
            else:
                post_caption = post.get("caption", "") or ""
                if final_caption and post_caption:
                    combined_caption = post_caption + "\n\n" + final_caption
                elif final_caption:
                    combined_caption = final_caption
                elif post_caption:
                    combined_caption = post_caption
                    if add_signature:
                        combined_caption += "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                else:
                    combined_caption = final_caption if add_signature else None

                if post["type"] == "photo" and post["file_id"]:
                    await bot.send_photo(chat_id=channel_id, photo=post["file_id"], caption=combined_caption)
                elif post["type"] == "video" and post["file_id"]:
                    await bot.send_video(chat_id=channel_id, video=post["file_id"], caption=combined_caption)
                elif post["type"] == "audio" and post["file_id"]:
                    await bot.send_audio(chat_id=channel_id, audio=post["file_id"], caption=combined_caption)
                elif post["type"] == "document" and post["file_id"]:
                    await bot.send_document(chat_id=channel_id, document=post["file_id"], caption=combined_caption)
                elif post["type"] == "voice" and post["file_id"]:
                    await bot.send_voice(chat_id=channel_id, voice=post["file_id"], caption=combined_caption)
                elif post["type"] == "animation" and post["file_id"]:
                    await bot.send_animation(chat_id=channel_id, animation=post["file_id"], caption=combined_caption)


            channel["pending_posts"] = max(0, channel.get("pending_posts", 0) - 1)
            channel["total_posts"] = channel.get("total_posts", 0) + 1
            
            await bot.send_message(chat_id, f"✅ **پست {i+1} با موفقیت ارسال شد**\n\n📢 {channel['name']}")
            
        except Exception as e:
            await bot.send_message(chat_id, f"❌ **خطا در ارسال پست {i+1}**\n\n📢 {channel['name']}\n💬 {str(e)}")

        start_time = start_time + timedelta(minutes=interval)

    if user_id in active_sessions:
        del active_sessions[user_id]
    if schedule_id in post_schedules:
        del post_schedules[schedule_id]
bot.run()



'''   
    adminid = message.user.id
    if admins[adminid]['add_admin']:
        await bot.send_message(message.chat.id,"⏰ *مرحله ۱ از ۳ - زمان شروع*\n"
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        f"ساعت ارسال پیام همگانی را بنویسید:\n\n"
        f"📝 *فرمت:* ۱۴:۳۰\n"
        f"🕐 *زمان فعلی:* {datetime.now().strftime('%H:%M')}\n\n"
        f"💡 *نکته:*\n"
        f"اگر زمان وارد شده گذشته باشد، برای فردای همان روز در نظر گرفته می‌شود\n"
        f'درصورت انصراف دستور /cancel را وارد کنید.\n'
        f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
    )
        chat_id = message.chat.id
        user_id = message.user.id
        def check_time(m: pyrobale.Message):
            return m.chat.id == chat_id and m.user.id == user_id and m.text
    
        try:
            msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_time)
            if msg.text == '/cancel':
                await bot.send_message(msg.chat.id,'عملیات لغو شد')
                return
            try:
                h, mi = map(int, msg.text.split(":"))
                now = datetime.now()
                start_time = now.replace(hour=h, minute=mi, second=0, microsecond=0)
                if start_time <= now:
                    start_time += timedelta(days=1)
                await bot.send_message(chat_id,
                    f"📝 *مرحله ۲  از ۳ - تنظیم کپشن*\n"
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                    f"لطفاً کپشن پیام همگانی را ارسال :\n\n"
                    f"💡 *راهنما:*\n"
                    f"• برای پست بدون کپشن /skip ارسال کنید\n"
                    f"• کپشن به پست‌های رسانه‌ای اضافه می‌شود و به پست های فورواردی نیز اصافه نمیشود\n"
                    f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                    f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬")
    
                def check_caption(m: pyrobale.Message):
                    return m.chat.id == chat_id and m.user.id == user_id and m.text
    
                try:
                    msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=60, check=check_caption)
        
                    caption = ""
                    if msg.text == '/cancel':
                        await bot.send_message(msg.chat.id,'عملیات لغو شد')
                        return
                    if msg.text and msg.text != "/skip":
                        caption = msg.text
        
                    await bot.send_message(chat_id,
                f"📨 *دریافت پست‌*\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"🔸 *محل :* \n"
                f"🔸 *زمان شروع:* {start_time.strftime('%H:%M')}\n"
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
                f"حالا پست‌ را ارسال کنید:\n\n"
                f"💡 *انواع پست قابل قبول:*\n"
                f"• 📝 متن\n• 🖼️ عکس\n• 🎬 ویدیو\n• 🔊 صدا\n"
                f"• 📄 فایل\n• 🎵 موزیک\n•↩️ فوروارد\n"
                f'درصورت انصراف دستور /cancel را وارد کنید.\n'
                f"▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬"
            )
            
            
            
                    await bot.send_message(chat_id, f"*📤 پست را ارسال کنید:*")
                
                    def check_post(m: pyrobale.Message):
                        return m.chat.id == chat_id and m.user.id == user_id
                
                    try:
                        if msg.text == '/cancel':
                            await bot.send_message(msg.chat.id,'عملیات لغو شد')
                            return
                        msg = await bot.wait_for(pyrobale.UpdatesTypes.MESSAGE, timeout=600, check=check_post)
                        post = {"type": None, "file_id": None, "content": None, "caption": None}

                        if msg.forward_origin:
                            post["type"] = "forward"
                            post["file_id"] = msg
                        elif msg.text:
                            post["type"] = "text"
                            post["content"] = msg.text
                        elif msg.photo:
                            post["type"] = "photo"
                            post["file_id"] = extract_file_id(msg.photo)
                            post["caption"] = msg.caption or ""
                        elif msg.video:
                            post["type"] = "video"
                            post["file_id"] = extract_file_id(msg.video)
                            post["caption"] = msg.caption or ""
                        elif msg.audio:
                            post["type"] = "audio"
                            post["file_id"] = extract_file_id(msg.audio)
                            post["caption"] = msg.caption or ""
                        elif msg.document:
                            post["type"] = "document"
                            post["file_id"] = extract_file_id(msg.document)
                            post["caption"] = msg.caption or ""
                        elif msg.voice:
                            post["type"] = "voice"
                            post["file_id"] = extract_file_id(msg.voice)
                            post["caption"] = msg.caption or ""
                        elif msg.gif:
                            post["type"] = "animation"
                            post["file_id"] = extract_file_id(msg.animation)
                            post["caption"] = msg.caption or ""
                            
                        await bot.send_message(chat_id, f"✅ پست  دریافت شد.")
                        try:
                            now = datetime.now()
                            wait_seconds = max((start_time - now).total_seconds(), 0)
                            if wait_seconds > 0:
                                await asyncio.sleep(wait_seconds)

                            if post["type"] == "text":
                                content = post["content"] or ""
                                
                                
                            else:
                                post_caption = post.get("caption", "") or ""
                                if caption and post_caption:
                                    combined_caption = post_caption + "\n\n" + caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif caption:
                                    combined_caption = caption + "\n[DΛЯMΛ](https://ble.ir/DARMABOT)"
                                elif post_caption:
                                    combined_caption = post_caption + "\n\n[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                else:
                                    combined_caption = "[DΛЯMΛ](https://ble.ir/DARMABOT)"

                                #این قسمت باید بجای چت ایدی یه چیزی بزنی به کل چت ایدی های ربات بفرسته یعنی به پیوی ها کانال ها و گروه ها  #M
                                if post["type"] == "forward" and post["file_id"] :
                                    mess = post["file_id"]
                                    await mess.forward(chat_id=1688651588)
                                elif post["type"] == "photo" and post["file_id"]:
                                    await bot.send_photo(chat_id=1688651588, photo=post["file_id"], caption=combined_caption)
                                elif post["type"] == "video" and post["file_id"]:
                                    await bot.send_video(chat_id=1688651588, video=post["file_id"], caption=combined_caption)
                                elif post["type"] == "audio" and post["file_id"]:
                                    await bot.send_audio(chat_id=1688651588, audio=post["file_id"], caption=combined_caption)
                                elif post["type"] == "document" and post["file_id"]:
                                    await bot.send_document(chat_id=1688651588, document=post["file_id"], caption=combined_caption)
                                elif post["type"] == "voice" and post["file_id"]:
                                    await bot.send_voice(chat_id=1688651588, voice=post["file_id"], caption=combined_caption)
                                elif post["type"] == "animation" and post["file_id"]:
                                    await bot.send_animation(chat_id=1688651588, animation=post["file_id"], caption=combined_caption)


                            
                            
                            await bot.send_message(chat_id, f"✅ *پست با موفقیت ارسال شد*")#سکسیش کن مثلا تعداد جاهایی که ارسال شده هم بنویسه  #M
                            
                        except Exception as e:
                            await bot.send_message(chat_id, f"❌ *خطا در ارسال پست *\n💬 {str(e)}")
                    except asyncio.TimeoutError:
                            await bot.send_message(chat_id, "⏰ زمان دریافت پست به پایان رسید.")
            
                except asyncio.TimeoutError:
                    await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
                    

            except:
                await bot.send_message(chat_id, "❌ فرمت اشتباه است.")
                
            
        except asyncio.TimeoutError:
            await bot.send_message(chat_id, "⏰ زمان به پایان رسید.")
            '''