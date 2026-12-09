"""Script principal: lee clientes y ventas, hace los 10 cálculos y genera el informe JSON."""

import csv
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


sys.path.insert(0, str(ROOT))

from src.client import Client
from src.client_collection import ClientCollection
from src.functional_utils import filter_sales_by_category, sum_amounts
from src.sale import Sale
from src.sales_collection import SalesCollection

CLIENTS_FILE = ROOT / "data" / "clients.json"
SALES_FILE = ROOT / "data" / "sales.csv"
REPORT_FILE = ROOT / "final_report.json"

MIN_SPENDING = 500  # gasto mínimo para considerar a un cliente de "alto gasto"
CATEGORY_TO_CHECK = "Electronics"  # categoría del cálculo 8

CLIENT_COLUMNS = ["client_id", "name", "country", "signup_date"]
SALE_COLUMNS = ["sale_id", "client_id", "product", "category", "amount", "date"]


# ---------------------------------------------------------------- lectura

def load_clients(path=CLIENTS_FILE):
    """Lee el JSON de clientes y devuelve una ClientCollection."""
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return ClientCollection([Client(**item) for item in data])


def load_sales(path=SALES_FILE):
    """Lee el CSV de ventas y devuelve una SalesCollection."""
    sales = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            sales.append(
                Sale(
                    sale_id=row["sale_id"],
                    client_id=int(row["client_id"]),  
                    product=row["product"],
                    category=row["category"],
                    amount=row["amount"],
                    date=row["date"],
                )
            )
    return SalesCollection(sales)


# ---------------------------------------------------------------- cálculos

def client_stats(clients, sales):
    """Cálculos 3, 4 y 5: gasto total, nº de ventas y media por venta de cada cliente."""
    stats = []
    for client in sorted(clients.clients, key=lambda c: c.client_id):
        stats.append(
            {
                "client_id": client.client_id,
                "name": client.name,
                "total_spent": round(sales.total_amount_by_client(client.client_id), 2),
                "sale_count": len(sales.sales_by_client(client.client_id)),
                "average_sale": round(sales.average_sale_by_client(client.client_id), 2),
            }
        )
    return stats


def top_client_by_country(clients_df, sales_df):
    """Cálculo 6: nombre del cliente que más ha gastado en cada país (con pandas)."""
    # Unión de clientes y ventas; "left" conserva también a los clientes sin ventas
    merged = clients_df.merge(sales_df, on="client_id", how="left")
    spent = merged.groupby(["country", "client_id", "name"])["amount"].sum().reset_index()
    # Para cada país, la fila con mayor gasto
    top = spent.loc[spent.groupby("country")["amount"].idxmax()]
    return dict(zip(top["country"], top["name"]))


def sales_by_category(sales_df):
    """Cálculo 7: total vendido por categoría (con pandas)."""
    totals = sales_df.groupby("category")["amount"].sum()
    return {category: round(float(total), 2) for category, total in totals.items()}


def top_client_in_category(clients, sales, category):
    """Cálculo 8: cliente con más ventas en una categoría (None si no hay ventas)."""
    category_sales = filter_sales_by_category(sales.sales, category)
    counts = {}
    for sale in category_sales:
        counts[sale.client_id] = counts.get(sale.client_id, 0) + 1
    if not counts:
        return None
    best_id = max(counts, key=counts.get)
    return clients.get_client_by_id(best_id).name


def high_spending_clients(clients, sales, minimum=MIN_SPENDING):
    """Cálculo 9: nombres de los clientes cuyo gasto total supera el mínimo."""
    names = []
    for client in clients.clients:
        if sales.total_amount_by_client(client.client_id) > minimum:
            names.append(client.name)
    return names


def monthly_sales(sales_df):
    """Cálculo 10: total de ventas por mes, con claves AAAA-MM (con pandas)."""
    df = sales_df.copy()  # no se modifica el DataFrame original
    df["month"] = pd.to_datetime(df["date"]).dt.to_period("M")
    totals = df.groupby("month")["amount"].sum()
    return {str(month): round(float(total), 2) for month, total in totals.items()}


# ---------------------------------------------------------------- informe

def generate_report(clients_path=CLIENTS_FILE, sales_path=SALES_FILE):
    """Lee los datos, hace los cálculos y devuelve el informe como diccionario."""
    clients = load_clients(clients_path)
    sales = load_sales(sales_path)
    sales_df = pd.DataFrame([sale.to_dict() for sale in sales.sales], columns=SALE_COLUMNS)
    clients_df = pd.DataFrame([client.to_dict() for client in clients.clients], columns=CLIENT_COLUMNS)

    return {
        "summary": {
            "total_clients": len(clients.clients),  # cálculo 1
            "total_sales": len(sales.sales),  # cálculo 2
            "total_revenue": round(sum_amounts(sales.sales), 2),
        },
        "clients": client_stats(clients, sales),
        "top_client_by_country": top_client_by_country(clients_df, sales_df),
        "sales_by_category": sales_by_category(sales_df),
        "high_spending_clients": high_spending_clients(clients, sales),
        "monthly_sales": monthly_sales(sales_df),
    }


def main():
    """Genera final_report.json y muestra por pantalla el cálculo 8."""
    report = generate_report()
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)
    print(f"Informe guardado en {REPORT_FILE}")

    # El cálculo 8 no tiene campo en el JSON final, así que se muestra aquí
    top = top_client_in_category(load_clients(), load_sales(), CATEGORY_TO_CHECK)
    print(f"Cliente con más ventas en {CATEGORY_TO_CHECK}: {top}")


if __name__ == "__main__":
    main()
