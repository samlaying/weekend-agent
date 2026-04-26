# 所有工具的 OpenAI function calling schema 定义
# LLM 会根据这些 schema 决定调用哪个工具、传什么参数

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "search_restaurants",
            "description": "搜索餐厅。可按菜系、人均预算、区域筛选。",
            "parameters": {
                "type": "object",
                "properties": {
                    "cuisine_type": {
                        "type": "string",
                        "description": "菜系类型，如：火锅、中餐、西餐、日料"
                    },
                    "max_price_per_person": {
                        "type": "integer",
                        "description": "人均预算上限（元）"
                    },
                    "min_rating": {
                        "type": "number",
                        "description": "最低评分，如4.5"
                    },
                    "area": {
                        "type": "string",
                        "description": "区域，如：三里屯、朝阳大悦城、国贸"
                    },
                    "tags": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "标签筛选，如：适合聚餐、有包间"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_activities",
            "description": "搜索本地活动/玩乐项目。可按类型、预算、是否适合儿童筛选。",
            "parameters": {
                "type": "object",
                "properties": {
                    "activity_type": {
                        "type": "string",
                        "description": "活动类型，如：桌游、亲子乐园、展览、citywalk、密室"
                    },
                    "max_price_per_person": {
                        "type": "integer",
                        "description": "人均预算上限（元）"
                    },
                    "kid_friendly": {
                        "type": "boolean",
                        "description": "是否需要适合儿童"
                    },
                    "max_duration_hours": {
                        "type": "number",
                        "description": "最长活动时长（小时）"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_restaurant_availability",
            "description": "查询指定餐厅当前是否有空位，以及预计等位时间。",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {
                        "type": "string",
                        "description": "餐厅ID"
                    }
                },
                "required": ["restaurant_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "make_restaurant_reservation",
            "description": "预订餐厅。确认方案后调用此工具完成预订。",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {"type": "string", "description": "餐厅ID"},
                    "party_size": {"type": "integer", "description": "用餐人数"},
                    "time": {"type": "string", "description": "预订时间，如：18:00"},
                    "name": {"type": "string", "description": "预订人姓名"}
                },
                "required": ["restaurant_id", "party_size", "time", "name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "book_activity",
            "description": "预订活动/玩乐项目。确认方案后调用。",
            "parameters": {
                "type": "object",
                "properties": {
                    "activity_id": {"type": "string", "description": "活动ID"},
                    "party_size": {"type": "integer", "description": "参与人数"},
                    "time": {"type": "string", "description": "开始时间，如：14:00"}
                },
                "required": ["activity_id", "party_size", "time"]
            }
        }
    }
]
