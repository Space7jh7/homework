def with_tax(price, rate = 0.2):
    price_rate = (price / 100) * 20
    return price_rate + price