# Практична робота №7, варіант 4 — розрахунок знижки (версія ДО виправлень)
# Автор: Жуковська Ірина, група З-41
import os
import math


def calculate_final_price(price, customer_type, promo_code, quantity, is_holiday, years):
    tax = 0.2
    temp = 0
    unused_total = price * quantity
    discount = 0
    if price == None:
        return 0
    if customer_type == "vip":
        if quantity > 10:
            if is_holiday:
                if years > 5:
                    discount = 0.35
                else:
                    discount = 0.3
            else:
                if years > 5:
                    discount = 0.25
                else:
                    discount = 0.2
        else:
            if is_holiday:
                discount = 0.15
            else:
                discount = 0.1
    elif customer_type == "regular":
        if quantity > 10:
            if is_holiday:
                if years > 5:
                    discount = 0.2
                else:
                    discount = 0.15
            else:
                if years > 5:
                    discount = 0.12
                else:
                    discount = 0.1
        else:
            if is_holiday:
                discount = 0.07
            else:
                discount = 0.05
    else:
        if is_holiday:
            discount = 0.05
        else:
            discount = 0
    if promo_code == "SALE10":
        discount = discount + 0.1
    elif promo_code == "SALE20":
        discount = discount + 0.2
    elif promo_code == "SALE10":
        discount = discount + 0.1
    if discount > 0.5:
        discount = 0.5
    total = price * quantity
    total = total - total * discount
    try:
        total = round(total, 2)
    except:
        pass
    return total


def calculate_price_for_cart(items, customer_type, promo_code, is_holiday, years):
    result = 0
    count = 0
    for item in items:
        price = item["price"]
        quantity = item["qty"]
        result = result + calculate_final_price(price, customer_type, promo_code, quantity, is_holiday, years)
    return result


def print_receipt(items, customer_type, promo_code, is_holiday, years):
    result = 0
    count = 0
    for item in items:
        price = item["price"]
        quantity = item["qty"]
        result = result + calculate_final_price(price, customer_type, promo_code, quantity, is_holiday, years)
    print("Разом до сплати: " + str(result) + " грн")


if __name__ == "__main__":
    cart = [{"price": 100, "qty": 12}, {"price": 250, "qty": 1}]
    print_receipt(cart, "vip", "SALE10", True, 6)
