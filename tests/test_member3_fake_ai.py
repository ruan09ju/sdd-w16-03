import config
import ai_service


def test_language_category_in_config():
    assert "語文" in config.CATEGORIES


def test_parse_reply_missing_price_as_zero():
    fake_reply = "計算機概論|語文|良好|0"
    parsed = ai_service.parse_reply(fake_reply)
    assert parsed is not None
    assert "0" in str(parsed)


def test_build_prompt_mentions_zero_for_missing_price():
    prompt = ai_service.build_prompt()
    assert "0" in prompt
