import csv
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

@dataclass
class Sale:
    sold_at: datetime
    event_id: int
    event_title: str
    event_date: date
    row: int
    seat: int
    price: int
    status: str
def read_sales(path: Path) -> list[Sale]:
    sales = []

    with path.open(encoding="utf-8", newline="") as scv_file:
        for record in csv.DictReader(scv_file):
            sale = Sale(
                sold_at=datetime.fromisoformat(record["sold_at"]),
                event_id=int(record["event_id"]),
                event_title=record["event_title"],
                event_date=date.fromisoformat(record["event_date"]),
                row=int(record["row"]),
                seat=int(record["seat"]),
                price=int(record["price"]),
                status=record["status"],
            )
            sales.append(sale)

    return sales