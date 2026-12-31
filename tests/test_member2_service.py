import ai_service
import database
import service


def test_post_book_includes_handover_notice(tmp_path):
    db_file = tmp_path / "test_books.db"
    database.init_db(str(db_file))
    fake_ai = ai_service.make_fake_ai("微積分|數學|良好|300")

    msg = service.post_book("大一微積分課本 300 元", ai=fake_ai, db_file=str(db_file))

    assert "已刊登" in msg
    assert "請於 7 天內與買家面交。" in msg
