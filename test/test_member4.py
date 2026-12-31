
import ai_service
import database
import service


def test_post_design_book_with_fake_ai(tmp_path):
    # 建立臨時測試資料庫
    db_file = str(tmp_path / "test_books.db")

    # 初始化資料庫
    database.init_db(db_file)

    # 建立假的 AI，不需要 API Key
    fake_ai = ai_service.make_fake_ai(
        "設計概論|設計|良好|300"
    )

    # 使用假的 AI 刊登書籍
    result = service.post_book(
        "設計概論課本八成新，賣300元",
        ai=fake_ai,
        db_file=db_file
    )

    # 確認刊登成功
    assert result ==  "已刊登 1 號：設計概論（設計，良好，300 元）。請於 7 天內與買家面交。"

    # 確認書籍有存進資料庫
    books = database.get_unsold("設計", db_file)

    assert len(books) == 1
    assert books[0]["title"] == "設計概論"
    assert books[0]["category"] == "設計"
    assert books[0]["condition"] == "良好"
    assert books[0]["price"] == 300
