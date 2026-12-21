from pydantic import BaseModel, Field


class Transaction(BaseModel):
    date: str
    store: str
    category: str
    amount: int = Field(gt=0)


# 거래내역 데이터 (메모리 저장)
transactions: list[dict] = [
    {"date": "2026-05-01", "store": "스타벅스",   "category": "식비", "amount": 4500},
    {"date": "2026-05-02", "store": "쿠팡",       "category": "쇼핑", "amount": 32000},
    {"date": "2026-05-03", "store": "넷플릭스",   "category": "구독", "amount": 13500},
    {"date": "2026-05-04", "store": "올리브영",   "category": "쇼핑", "amount": 27000},
    {"date": "2026-05-05", "store": "배달의민족", "category": "식비", "amount": 18000},
]


def add_transaction(transaction: Transaction) -> dict:
    t = transaction.model_dump()
    transactions.append(t)
    return t
