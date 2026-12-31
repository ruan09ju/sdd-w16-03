import ai_service
import database
import service


def test_post_book(tmp_path):
    db = str(tmp_path / "test.db")
    database.init_db(db)
    message = service.post_book("微積分課本", ai_service.make_fake_ai(), db)
    assert message.startswith("已刊登 1 號：微積分")