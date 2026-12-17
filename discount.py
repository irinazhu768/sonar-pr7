"""Практична робота №7, варіант 4 — розрахунок знижки (версія ПІСЛЯ виправлень).

Автор: Жуковська Ірина, група З-41.
"""

MAX_DISCOUNT = 0.5
BULK_QUANTITY = 10
LOYAL_YEARS = 5

# Знижка для великого замовлення: (свято, постійний клієнт) -> знижка
VIP_RATES = {
    (True, True): 0.35, (True, False): 0.30,
    (False, True): 0.25, (False, False): 0.20,
}
REGULAR_RATES = {
    (True, True): 0.20, (True, False): 0.15,
    (False, True): 0.12, (False, False): 0.10,
}
SMALL_ORDER_RATES = {
    "vip": {True: 0.15, False: 0.10},
    "regular": {True: 0.07, False: 0.05},
}
GUEST_RATES = {True: 0.05, False: 0.0}
PROMO_CODES = {"SALE10": 0.10, "SALE20": 0.20}


def base_discount(customer_type, quantity, is_holiday, years):
    """Повертає базову знижку клієнта без промокоду."""
    is_bulk = quantity > BULK_QUANTITY
    is_loyal = years > LOYAL_YEARS
    if customer_type not in SMALL_ORDER_RATES:
        return GUEST_RATES[is_holiday]
    if not is_bulk:
        return SMALL_ORDER_RATES[customer_type][is_holiday]
    rates = VIP_RATES if customer_type == "vip" else REGULAR_RATES
    return rates[(is_holiday, is_loyal)]


def calculate_final_price(price, customer_type, promo_code, quantity, is_holiday, years):
    """Фінальна ціна позиції з урахуванням знижки (не більше 50 %)."""
    if price is None or price < 0 or quantity < 0:
        raise ValueError("Ціна і кількість мають бути невід'ємними")
    discount = base_discount(customer_type, quantity, is_holiday, years)
    discount += PROMO_CODES.get(promo_code, 0.0)
    discount = min(discount, MAX_DISCOUNT)
    total = price * quantity
    return round(total * (1 - discount), 2)


def cart_total(items, customer_type, promo_code, is_holiday, years):
    """Сума кошика з урахуванням знижок."""
    return sum(
        calculate_final_price(item["price"], customer_type, promo_code, item["qty"], is_holiday, years)
        for item in items
    )


def print_receipt(items, customer_type, promo_code, is_holiday, years):
    """Друкує підсумок чека."""
    total = cart_total(items, customer_type, promo_code, is_holiday, years)
    print(f"Разом до сплати: {total} грн")


if __name__ == "__main__":
    cart = [{"price": 100, "qty": 12}, {"price": 250, "qty": 1}]
    print_receipt(cart, "vip", "SALE10", True, 6)
