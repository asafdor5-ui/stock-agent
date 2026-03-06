import yfinance as yf
import pandas_ta as ta
import requests
import json

# הגדרות - כאן נשים את ה-Webhook שלך בהמשך
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1479469908315209858/n1oyxx5iqRTO6z0JmUlougw1nXmK62myXOJUSl-gLr2XWoncqpi_Blkr1hrN_0hWeGpU"

# רשימת מניות לדוגמה (חברות ענק מעל מיליארד דולר)
# אפשר להוסיף כאן עוד טיקרים כמו 'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'TSLA'
tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'TSLA', 'META', 'BRK-B', 'V', 'JNJ']

def check_stocks():
    messages = []
    
    for ticker in tickers:
        try:
            # משיכת נתונים
            data = yf.download(ticker, period="1y", interval="1d", progress=False)
            
            # חישוב RSI (מדד עוצמה יחסית) - אם הוא מתחת ל-30 המניה ב"מכירת יתר" וזה סימן אופטימי
            data['RSI'] = ta.rsi(data['Close'])
            
            current_rsi = data['RSI'].iloc[-1]
            current_price = data['Close'].iloc[-1]
            
            # לוגיקה פשוטה: אם ה-RSI נמוך מ-35, זו נקודת כניסה מעניינת
            if current_rsi < 35:
                messages.append(f"🟢 **הזדמנות במניית {ticker}!**\nמחיר נוכחי: ${current_price:.2f}\nמדד RSI: {current_rsi:.2f} (מכירת יתר - כניסה אופטימית)")
        
        except Exception as e:
            print(f"שגיאה בניתוח {ticker}: {e}")

    if messages:
        final_msg = "📊 **דו\"ח סוכן בורסה - נקודות כניסה אופטימיות:**\n\n" + "\n\n".join(messages)
        payload = {"content": final_msg}
        requests.post(DISCORD_WEBHOOK_URL, data=json.dumps(payload), headers={'Content-Type': 'application/json'})
    else:
        # הודעה לדיסקורד שאין כרגע הזדמנויות
        payload = {"content": "🔍 הסוכן סרק את השוק ולא מצא נקודות כניסה אופטימיות כרגע."}
        requests.post(DISCORD_WEBHOOK_URL, data=json.dumps(payload), headers={'Content-Type': 'application/json'})

if __name__ == "__main__":
    check_stocks()
