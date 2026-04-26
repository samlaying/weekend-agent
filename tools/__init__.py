from .restaurant import search_restaurants, check_restaurant_availability, make_restaurant_reservation
from .activity import search_activities, book_activity

# 工具名 → 函数的映射，Agent 调度时用
TOOL_MAP = {
    "search_restaurants": search_restaurants,
    "check_restaurant_availability": check_restaurant_availability,
    "make_restaurant_reservation": make_restaurant_reservation,
    "search_activities": search_activities,
    "book_activity": book_activity,
}
