"""應用邏輯：檢查、訊息、預設值、排序。"""
import re

import ai_service
import config
import database


def post_book(description, ai=ai_service.ask_groq, db_file=config.DB_FILE):
    description = (description or "").strip()
    if not description:
        return "請輸入刊登內容。"
    if len(description) > config.MAX_DESCRIPTION_LENGTH:
        return f"描述太長，請在 {config.MAX_DESCRIPTION_LENGTH} 字以內。"
    try:
        book = ai(description)
    except Exception as error:
        print(f"AI 呼叫失敗：{type(error).__name__}: {error}")  # 只印在終端機，方便除錯
        return "AI 暫時無法回應，請稍後再試。"

    title, category = book["title"], book["category"]
    if not title or title == config.UNKNOWN:
        return "請寫出書名。"
    if category == config.UNKNOWN:
        return "請說明是哪一類的書（例如：程式設計、數學、管理）。"
    price_text = str(book["price"])
    if not re.fullmatch(r"[0-9]+", price_text) or not config.MIN_PRICE <= int(price_text) <= config.MAX_PRICE:
        return f"請寫出 {config.MIN_PRICE} 到 {config.MAX_PRICE} 元的價格。"

    condition = book["condition"]
    if condition == config.UNKNOWN:
        condition = config.DEFAULT_CONDITION
    price = int(price_text)
    new_id = database.add_listing(description, title, category, condition, price, db_file)
    return f"已刊登 {new_id} 號：{title}（{category}，{condition}，{price} 元）。請於 7 天內與買家面交。"


def search_books(category, db_file=config.DB_FILE):
    """回傳 (訊息, 表格列)。"""
    selected = None if category == config.ALL_CATEGORIES else category
    books = sorted(database.get_unsold(selected, db_file), key=lambda b: (b["price"], b["id"]))
    if not books:
        return "目前沒有符合的二手書。", []
    rows = [[b["id"], b["title"], b["category"], b["condition"], b["price"]] for b in books]
    return "", rows


def mark_sold(listing_id, db_file=config.DB_FILE):
    text = str(listing_id or "").strip()
    if not text:
        return "請輸入刊登編號。"
    book = None
    if re.fullmatch(r"[0-9]{1,18}", text):
        book = database.get_listing(int(text), db_file)
    if book is None:
        return f"找不到 {text} 號刊登。"
    if book["sold"]:
        return f"{book['id']} 號已經售出了。"
    database.set_sold(book["id"], db_file)
    return f"{book['id']} 號已標記為售出。"
