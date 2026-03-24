import os
import asyncio
import requests
from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ====== 設定區 ======
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
MY_TELEGRAM_ID = int(os.environ["MY_TELEGRAM_ID"])
GAS_ACCOUNT = os.environ["GAS_ACCOUNT"]
GAS_PHONE_ZONE = os.environ["GAS_PHONE_ZONE"]
GAS_PHONE_NUMBER = os.environ["GAS_PHONE_NUMBER"]
# ====================

BASE_URL = "https://www.shinshingas.com.tw"
LOGIN_URL = f"{BASE_URL}/Customer_Service/gas_degree/consumer_diyUserNo"

def get_viewstate(soup, field):
    tag = soup.find("input", {"name": field})
    return tag["value"] if tag else ""

def fill_gas(reading: str) -> str:
    try:
        session = requests.Session()
        session.headers.update({
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        })

        # 步驟 1：取得登入頁面
        res = session.get(LOGIN_URL, timeout=30)
        soup = BeautifulSoup(res.text, "html.parser")

        viewstate = get_viewstate(soup, "__VIEWSTATE")
        viewstate_gen = get_viewstate(soup, "__VIEWSTATEGENERATOR")
        event_validation = get_viewstate(soup, "__EVENTVALIDATION")

        # 步驟 2：送出帳號驗證
        login_data = {
            "__VIEWSTATE": viewstate,
            "__VIEWSTATEGENERATOR": viewstate_gen,
            "__EVENTVALIDATION": event_validation,
            "ctl00$ContentPlaceHolder1$AccountNO": GAS_ACCOUNT,
            "ctl00$ContentPlaceHolder1$txtZone": GAS_PHONE_ZONE,
            "ctl00$ContentPlaceHolder1$txtTel": GAS_PHONE_NUMBER,
            "ctl00$ContentPlaceHolder1$Button1": "確認送出",
        }

        res2 = session.post(LOGIN_URL, data=login_data, timeout=30)
        soup2 = BeautifulSoup(res2.text, "html.parser")
        degree_url = res2.url

        # 步驟 3：確認有跳到度數填報頁
        if degree_url == LOGIN_URL:
            return "❌ 帳號驗證失敗，請確認用戶號碼和電話是否正確。"

        # 步驟 4：把度數補齊到 4 碼並拆成單個數字
        reading_padded = reading.zfill(4)
        no1, no2, no3, no4 = reading_padded[0], reading_padded[1], reading_padded[2], reading_padded[3]

        viewstate2 = get_viewstate(soup2, "__VIEWSTATE")
        viewstate_gen2 = get_viewstate(soup2, "__VIEWSTATEGENERATOR")
        event_validation2 = get_viewstate(soup2, "__EVENTVALIDATION")
        hiddata = get_viewstate(soup2, "ctl00$ContentPlaceHolder1$hidData")

        degree_data = {
            "__VIEWSTATE": viewstate2,
            "__VIEWSTATEGENERATOR": viewstate_gen2,
            "__EVENTVALIDATION": event_validation2,
            "ctl00$ContentPlaceHolder1$hidData": hiddata,
            "ctl00$ContentPlaceHolder1$no1": no1,
            "ctl00$ContentPlaceHolder1$no2": no2,
            "ctl00$ContentPlaceHolder1$no3": no3,
            "ctl00$ContentPlaceHolder1$no4": no4,
            "ctl00$ContentPlaceHolder1$LinkButton1": "確認送出",
        }

        res3 = session.post(degree_url, data=degree_data, timeout=30)
        soup3 = BeautifulSoup(res3.text, "html.parser")
        body_text = soup3.get_text()

        print(f"最終頁面文字（前300字）：{body_text[:300]}")

        if "成功" in body_text or "謝謝" in body_text or "完成" in body_text or "欣欣天然氣" in body_text:
            return f"✅ 度數 {reading} 填寫成功！"
        else:
            return f"⚠️ 已送出，但無法確認結果，請手動確認網站。"

    except Exception as e:
        return f"❌ 發生錯誤：{str(e)}"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != MY_TELEGRAM_ID:
        return
    await update.message.reply_text(
        "👋 欣欣瓦斯自報度數機器人啟動！\n\n"
        "使用方式：\n"
        "/gas 1234  ← 填入本月度數\n"
        "/help      ← 查看說明"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != MY_TELEGRAM_ID:
        return
    await update.message.reply_text(
        "📖 使用說明：\n\n"
        "/gas [度數]  自動填寫本月度數\n"
        "範例：/gas 123 或 /gas 1234\n\n"
        "⚠️ 度數最多 4 碼，請確認正確再送出"
    )

async def gas_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != MY_TELEGRAM_ID:
        return

    if not context.args:
        await update.message.reply_text("⚠️ 請輸入度數，例如：/gas 1234")
        return

    reading = context.args[0]

    if not reading.isdigit():
        await update.message.reply_text("⚠️ 度數請輸入純數字，例如：/gas 1234")
        return

    if len(reading) > 4:
        await update.message.reply_text("⚠️ 度數不可超過 4 碼，請重新輸入")
        return

    msg = await update.message.reply_text(f"⏳ 正在填寫度數 {reading}，請稍候...")

    # 用 asyncio.to_thread 避免阻塞 event loop
    result = await asyncio.to_thread(fill_gas, reading)
    await msg.edit_text(result)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("gas", gas_command))

print("✅ Bot 已啟動，等待指令中...")
app.run_polling()