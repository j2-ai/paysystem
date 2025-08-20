import os
import requests
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

# ✅ 카카오 API 키 불러오기
with open(r"C:\Users\diva\Desktop\kakao_api.txt", "r", encoding="utf-8") as f:
    KAKAO_API_KEY = f.read().strip()

# ✅ 텔레그램 API 키
with open(r"C:\Users\diva\PycharmProjects\Trelegram\BOT_API", "r", encoding="utf-8") as f:
    BOT_TOKEN = f.read().strip()

# 본인 텔레그램 chat_id 필요
CHAT_ID = "여기에_본인_chat_id"
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"


@app.get("/", response_class=HTMLResponse)
def serve_map():
    """카카오 맵 데모 HTML 반환"""
    with open("map_demo.html", "r", encoding="utf-8") as f:
        html = f.read()
    html = html.replace("{{KAKAO_API_KEY}}", KAKAO_API_KEY)
    return html


@app.post("/trigger")
def trigger_event():
    """카페 반경 300m 진입 시 텔레그램으로 주문 권유"""
    message = (
        "☕ 출근길 단골 카페 근처에 도착하셨어요!\n\n"
        "오늘은 무엇으로 시작할까요?\n"
        "👉 아이스 아메리카노\n"
        "👉 핫 아메리카노\n"
        "👉 아이스 라떼\n\n"
        "메뉴명을 입력해주세요 🙏"
    )

    try:
        resp = requests.post(TELEGRAM_API, json={"chat_id": CHAT_ID, "text": message})
        resp.raise_for_status()
        print("🔥 텔레그램 메시지 전송 완료")
    except Exception as e:
        print("❌ 텔레그램 전송 실패:", e)

    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="0.0.0.0", port=5000, reload=True)
