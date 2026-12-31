"""AI 呼叫與解讀。"""
import os

import config


def build_prompt():
    return (
        "你是二手教科書刊登助手。請從使用者的描述判斷書名、科目類別、書況和價格。\n"
        f"類別只能是：{'、'.join(config.CATEGORIES)}\n"
        f"書況只能是：{'、'.join(config.CONDITIONS)}\n"
        "價格只寫阿拉伯數字；描述中沒有寫價格時，價格寫 0。\n"
        "只回一行，格式：書名|類別|書況|價格\n"
        "例如：微積分|數學|良好|300"
    )



def parse_reply(reply):
    """把 AI 回覆整理成欄位；不在清單內的類別與書況視為未知。"""
    lines = (reply or "").strip().splitlines()
    if not lines:
        raise ValueError("AI 回覆是空的")
    parts = [p.strip() for p in lines[0].split("|")]
    if len(parts) != 4:
        raise ValueError("AI 回覆格式錯誤")
    title, category, condition, price = parts
    return {
        "title": title,
        "category": category if category in config.CATEGORIES else config.UNKNOWN,
        "condition": condition if condition in config.CONDITIONS else config.UNKNOWN,
        "price": price,
    }


def ask_groq(description):
    # 在函式內載入，測試時不需要 groq 套件和 API key
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()
    client = Groq(api_key=os.environ["GROQ_API_KEY"], timeout=30)
    response = client.chat.completions.create(
        model=config.MODEL_NAME,
        messages=[
            {"role": "system", "content": build_prompt()},
            {"role": "user", "content": description},
        ],
        temperature=0,
        reasoning_effort="low",
    )
    return parse_reply(response.choices[0].message.content)


def make_fake_ai(reply="微積分|數學|良好|300"):
    """假的 AI：不連網路，固定回覆指定內容，給測試用。"""
    def fake_ai(description):
        return parse_reply(reply)
    return fake_ai
