import json
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "mock_data" / "restaurants.json"

def _load_restaurants():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def search_restaurants(cuisine_type=None, max_price_per_person=None,
                       min_rating=None, area=None, tags=None):
    """搜索餐厅，支持多维度筛选"""
    results = _load_restaurants()

    if cuisine_type:
        results = [r for r in results if cuisine_type in r["type"]]
    if max_price_per_person:
        results = [r for r in results if r["avg_price"] <= max_price_per_person]
    if min_rating:
        results = [r for r in results if r["rating"] >= min_rating]
    if area:
        results = [r for r in results if area in r["address"]]
    if tags:
        results = [r for r in results if any(t in r["tags"] for t in tags)]

    return results

def check_restaurant_availability(restaurant_id):
    """查询餐厅是否有空位"""
    restaurants = _load_restaurants()
    for r in restaurants:
        if r["id"] == restaurant_id:
            return {
                "restaurant": r["name"],
                "available_tables": r["available_tables"],
                "has_space": r["available_tables"] > 0,
                "estimated_wait_min": r["wait_time_min"] if r["available_tables"] == 0 else 0
            }
    return {"error": f"未找到餐厅 {restaurant_id}"}

def make_restaurant_reservation(restaurant_id, party_size, time, name):
    """Mock 预订餐厅"""
    info = check_restaurant_availability(restaurant_id)
    if not info.get("has_space", False):
        return {
            "success": False,
            "message": f"{info['restaurant']} 当前无空位，预计等位 {info['estimated_wait_min']} 分钟。建议换一家或提前排队。"
        }
    return {
        "success": True,
        "message": f"已成功预订 {info['restaurant']}，{name}，{party_size}人，{time}到店。",
        "reservation_id": f"RES-{restaurant_id}-{name}"
    }
