# 한도 데이터
LIMITS = {
    "식비": 30000,
    "쇼핑": 50000,
    "구독": 20000,
}


# 카테고리별 지출 합계를 딕셔너리로 변환
def get_category_total(transactions):
    total = {}
    for t in transactions:
        category = t["category"]
        total[category] = total.get(category, 0) + t["amount"]  # 기존 지출 + 새 지출 (없으면 0부터)
    return total


# 한도와 카테고리별 지출 합계 비교
def get_limit_status(category_total):
    result = []
    for category, limit in LIMITS.items():
        used = category_total.get(category, 0)
        result.append({
            "category": category,
            "limit": limit,
            "used": used,
            "over": max(used - limit, 0),
            "exceeded": used > limit,
        })
    return result
