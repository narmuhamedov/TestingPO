def caclulate_price(price: float, is_vip: bool=False, promo_code: str='')->float:
    if price <= 0:
        raise ValueError ('Цена должна быть выше 0')

    discount = 0.0

    if is_vip:
        discount += 0.15

    if promo_code == "SALE10":
        discount += 0.10

    if promo_code == "SUPER50":
        discount += 0.50

    final_price = price * (1 - discount)
    return round(max(final_price, 0.0), 2)
