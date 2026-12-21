# 총 지출, 최다 지출 카테고리, 거래 건수, 1건당 평균 지출 계산
def get_report(transactions, category_total):
    count = len(transactions)  # 거래 건수
    if count == 0:
        return {"total_amount": 0, "top_category": None, "top_amount": 0, "count": 0, "average": 0}

    total_amount = sum(t["amount"] for t in transactions)  # 모든 지출 합산
    top_category = max(category_total, key=lambda k: category_total[k])  # 지출이 가장 큰 카테고리
    top_amount = category_total[top_category]
    return {
        "total_amount": total_amount,
        "top_category": top_category,
        "top_amount": top_amount,
        "count": count,
        "average": total_amount // count,  # 1건당 평균 지출
    }
