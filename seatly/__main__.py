import sys
from pathlib import Path

from seatly.parser import ParseError, read_sales


def main():
    path = Path("data/sales_001.csv")

    try:
        sales = read_sales(path)
    except (ParseError, FileNotFoundError) as error:
        print(f"Ошибка: {error}")
        sys.exit(1)

    print(f"Загружено продаж: {len(sales)}")
    if sales:
        print(sales[0])


if __name__ == "__main__":
    main()