from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from finance.transactions import Transaction, transactions, add_transaction
from finance.category import get_category_total, get_limit_status
from finance.report import get_report

app = FastAPI(title="가계부 API")

STATIC_DIR = Path(__file__).parent / "static"


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/transactions")
def list_transactions():
    return transactions


@app.post("/transactions", status_code=201)
def create_transaction(transaction: Transaction):
    return add_transaction(transaction)


@app.get("/categories")
def category_totals():
    return get_category_total(transactions)


@app.get("/limits")
def limit_warnings():
    return get_limit_status(get_category_total(transactions))


@app.get("/report")
def monthly_report():
    return get_report(transactions, get_category_total(transactions))
