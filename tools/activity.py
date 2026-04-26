import json
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "mock_data" / "activities.json"

def _load_activities():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def search_activities(activity_type=None, max_price_per_person=None,
                      kid_friendly=None, max_duration_hours=None):
    """搜索活动/玩乐项目"""
    results = _load_activities()

    if activity_type:
        results = [a for a in results if activity_type in a["type"]]
    if max_price_per_person is not None:
        results = [a for a in results if a["price_per_person"] <= max_price_per_person]
    if kid_friendly is not None:
        results = [a for a in results if a["kid_friendly"] == kid_friendly]
    if max_duration_hours:
        results = [a for a in results if a["duration_hours"] <= max_duration_hours]

    return results

def book_activity(activity_id, party_size, time):
    """Mock 预订活动"""
    activities = _load_activities()
    for a in activities:
        if a["id"] == activity_id:
            if a["current_available"] < party_size:
                return {
                    "success": False,
                    "message": f"{a['name']} 当前剩余名额 {a['current_available']}，不足 {party_size} 人。"
                }
            return {
                "success": True,
                "message": f"已预订 {a['name']}，{party_size}人，{time}开始，预计 {a['duration_hours']} 小时。",
                "booking_id": f"BK-{activity_id}"
            }
    return {"error": f"未找到活动 {activity_id}"}
