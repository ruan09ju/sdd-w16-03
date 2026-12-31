"""設定：只放常數，不放邏輯。"""
CATEGORIES = ["程式設計", "數學", "管理", "通識", "其他", "經濟", "物理", "設計"]

CONDITIONS = ["全新", "良好", "普通"]
DEFAULT_CONDITION = "普通"
UNKNOWN = "未知"
ALL_CATEGORIES = "全部"

MIN_PRICE = 1
MAX_PRICE = 2000
MAX_DESCRIPTION_LENGTH = 200

MODEL_NAME = "openai/gpt-oss-20b"
DB_FILE = "books.db"
