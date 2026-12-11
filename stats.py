# Write your imports here
from .entity import *
from .item import *


class OrderType:
    # Do not change this enum
    ASC = 0
    DES = 1


class Statistics:
    def __init__(self, bills: list[Bill]):
        # Do not change this method
        self.bills = bills

    def find_top_sell_product(self) -> (Product, int):
        # Write here your code
        counts = {}  # keyed by Product (hash/eq use product_id)
        for bill in self.bills:
            for product in bill.products:
                counts[product] = counts.get(product, 0) + 1
        if not counts:
            return None
        top = max(counts, key=counts.get)  # ties: first one found
        return top, counts[top]

    def find_top_two_sellers(self) -> list:
        # Write here your code
        totals = {}  # keyed by Seller (hash/eq use dni)
        for bill in self.bills:
            totals[bill.seller] = totals.get(bill.seller, 0.0) + bill.calculate_total()
        ranking = sorted(totals, key=totals.get, reverse=True)
        return ranking[:2]

    def find_buyer_lowest_total_purchases(self) -> (Buyer, float):
        # Write here your code
        totals = {}  # keyed by Buyer (hash/eq use dni)
        for bill in self.bills:
            totals[bill.buyer] = totals.get(bill.buyer, 0.0) + bill.calculate_total()
        if not totals:
            return None
        lowest = min(totals, key=totals.get)
        return lowest, totals[lowest]

    def order_products_by_tax(self, order_type: OrderType) -> tuple:
        # Write here your code
        products = {}
        for bill in self.bills:
            for product in bill.products:
                products.setdefault(product, None)
        result = [(p, round(p.calculate_total_taxes(), 2)) for p in products]
        return sorted(result, key=lambda t: t[1],
                      reverse=(order_type == OrderType.DES))

    def show(self):
        # Do not change this method
        print("Bills")
        for bill in self.bills:
            bill.print()
