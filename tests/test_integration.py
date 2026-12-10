"""0D（加分題 A）：整合測試。從「一句話」經過假 AI，一路測到資料庫。

上面是老師的範例；請加上你的測試。
"""
import service


# ---------------- 範例（老師提供）----------------
# def test_register_by_sentence(db, fake_ai):
#     ask = fake_ai({"我在餐廳撿到一張學生證": "登記|學生證|餐廳"})
#     result = service.handle_message(db, "我在餐廳撿到一張學生證", "", ask)
#     assert result["ok"] is True


# ---------------- 請從這裡開始加 ----------------
def test_register_then_search(db, fake_ai):
    ask = fake_ai({
        "我在圖書館撿到一把雨傘": "登記|雨傘|圖書館",
        "有人在圖書館撿到雨傘嗎": "查詢|雨傘|圖書館",
    })
    res1 = service.handle_message(db, "我在圖書館撿到一把雨傘", "", ask)
    assert res1["ok"] is True
    res2 = service.handle_message(db, "有人在圖書館撿到雨傘嗎", "", ask)
    assert res2["ok"] is True
    assert len(res2["data"]["items"]) == 1


def test_claim_twice_by_sentence_fails(sample_db, fake_ai):
    ask = fake_ai({"我要認領2號": "認領|水壺|餐廳"})
    res1 = service.handle_message(sample_db, "我要認領2號", "王小明", ask)
    assert res1["ok"] is True
    res2 = service.handle_message(sample_db, "我要認領2號", "李小華", ask)
    assert res2["ok"] is False


def test_irrelevant_sentence(db, fake_ai):
    ask = fake_ai({"幫我推薦晚餐": "無關|未知|未知"})
    result = service.handle_message(db, "幫我推薦晚餐", "", ask)
    assert result["ok"] is False


def test_ai_no_reply(db, fake_ai):
    ask = fake_ai({})
    result = service.handle_message(db, "請問現在幾點", "", ask)
    assert result["ok"] is False


def test_blank_input(db, fake_ai):
    ask = fake_ai({})
    result = service.handle_message(db, "   ", "", ask)
    assert result["ok"] is False