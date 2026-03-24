# 欣欣瓦斯自報度數機器人

一個自動化的 Telegram 機器人，幫助您快速填寫欣欣天然氣的每月度數報告。

## 📋 功能

- ✅ 自動登入欣欣天然氣官網
- ✅ 自動填寫每月度數
- ✅ 透過 Telegram 指令快速操作
- ✅ 實時反饋填報結果
- ✅ 安全的認證方式（基於帳戶號碼和電話號碼）

## 🚀 快速開始

### 前置需求

- Python 3.11 或以上版本
- Telegram Bot（需要向 [@BotFather](https://t.me/botfather) 申請）
- 欣欣天然氣帳戶（帳戶號碼、電話區碼、電話號碼）

### 安裝步驟

1. **克隆此倉庫**
   ```bash
   git clone https://github.com/mickmix9/shinshin-gas-meter-bot.git
   cd shinshin-gas-meter-bot
   ```

2. **安裝依賴套件**
   ```bash
   pip install -r requirements.txt
   ```

3. **設定環境變量**
   建立 `.env` 檔案或直接在終端機設定以下環境變量：
   ```bash
   export TELEGRAM_TOKEN="你的Telegram Bot Token"
   export MY_TELEGRAM_ID="你的Telegram用戶ID"
   export GAS_ACCOUNT="欣欣天然氣帳戶號碼"
   export GAS_PHONE_ZONE="電話區碼（例如：02、03）"
   export GAS_PHONE_NUMBER="電話號碼"
   ```

4. **運行機器人**
   ```bash
   python bot.py
   ```

## 🔧 環境變量說明

| 變量名 | 說明 | 範例 |
|--------|------|------|
| `TELEGRAM_TOKEN` | Telegram Bot 的 API Token | `123456789:ABCDefGHiJKlmnoPQRstUVwxyz` |
| `MY_TELEGRAM_ID` | 您的 Telegram 用戶 ID（數字）| `987654321` |
| `GAS_ACCOUNT` | 欣欣天然氣帳戶號碼 | `1234567890` |
| `GAS_PHONE_ZONE` | 電話區碼 | `02`、`03`、`04` 等 |
| `GAS_PHONE_NUMBER` | 電話號碼 | `12345678` |

### 如何取得 Telegram Bot Token 和 User ID

1. 與 [@BotFather](https://t.me/botfather) 聊天
2. 輸入 `/newbot` 建立新機器人
3. 獲得 Bot Token
4. 與你的新機器人聊天，然後訪問 `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates` 查看你的 User ID

## 💬 使用方法

在 Telegram 中與機器人對話，使用以下指令：

### `/start`
啟動機器人，查看歡迎訊息和基本使用說明

```
/start
```

### `/gas [度數]`
自動填寫本月度數

```
/gas 1234     ← 填寫 4 位度數
/gas 123      ← 填寫 3 位度數（會自動補 0）
/gas 12       ← 填寫 2 位度數（會自動補 0）
```

### `/help`
查看詳細使用說明

```
/help
```

## 🐳 Docker 運行

本專案包含 Dockerfile，您可以使用 Docker 快速部署：

1. **建立 Docker 映像**
   ```bash
   docker build -t shinshin-gas-meter-bot .
   ```

2. **運行容器**
   ```bash
   docker run -d \
     -e TELEGRAM_TOKEN="你的Token" \
     -e MY_TELEGRAM_ID="你的ID" \
     -e GAS_ACCOUNT="帳戶號碼" \
     -e GAS_PHONE_ZONE="區碼" \
     -e GAS_PHONE_NUMBER="電話號碼" \
     --name gas-bot \
     shinshin-gas-meter-bot
   ```

## ⚠️ 重要注意事項

- **安全性**：請勿將你的 Bot Token 和帳戶資訊分享給他人
- **僅限授權用戶**：此機器人只接受 `MY_TELEGRAM_ID` 設定的用戶指令，其他用戶無法使用
- **度數限制**：度數最多為 4 位數字，請確認無誤後再送出
- **填報結果**：機器人會自動確認填報是否成功，但建議在填報後到官網再確認一次
- **官網限制**：如果欣欣天然氣官網進行維護或更新，可能導致機器人無法正常運作

## 🔍 工作原理

1. 機器人接收 `/gas` 指令和度數
2. 自動登入欣欣天然氣官網（https://www.shinshingas.com.tw）
3. 輸入帳戶號碼和電話號碼進行驗證
4. 跳轉到度數填報頁面
5. 自動填寫度數並送出
6. 確認填報結果並回傳訊息給用戶

## 📦 依賴套件

- `python-telegram-bot==20.7` - Telegram Bot API 封裝
- `requests==2.31.0` - HTTP 請求庫
- `beautifulsoup4==4.12.2` - HTML 解析庫

## 📝 授權

此專案採用 MIT 授權，詳見 LICENSE 檔案。

## 🤝 貢獻

歡迎提交 Issue 或 Pull Request！

## 📞 技術支援

如有問題或建議，請在 GitHub 提交 Issue。

---

**免責聲明**：本機器人是個人開發的自動化工具，與欣欣天然氣公司無關。使用者應自行承擔使用此工具的一切責任。
