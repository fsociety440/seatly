from pathlib import Path

from seatly.parser import read_sales


def main():
    sales = read_sales(Path("data/sales_001.csv"))
    print(f"Загружено продаж: {len(sales)}")
    print(sales[0])


if __name__ == "__main__":
    main()