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

class ParseError(ValueError):
    pass


def parse_sale(record: dict[str, str]) -> Sale:
    try:
        return Sale(
            sold_at=datetime.fromisoformat(record["sold_at"]),
            event_id=int(record["event_id"]),
            event_title=record["event_title"],
            event_date=date.fromisoformat(record["event_date"]),
            row=int(record["row"]),
            seat=int(record["seat"]),
            price=int(record["price"]),
            status=record["status"],
        )
    except ValueError as error:
        raise ParseError(f"Не удалось разобрать продажу: {error}") from error


def read_sales(path: Path) -> list[Sale]:
    sales = []

    with path.open(encoding="utf-8", newline="") as csv_file:
        for record in csv.DictReader(csv_file):
            try:
                sale = parse_sale(record)
            except ParseError:
                continue

            sales.append(sale)

    return sales