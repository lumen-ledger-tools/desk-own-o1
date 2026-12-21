RATE = 3
MIN_TOTAL = 1


def total(amount):
    return max(MIN_TOTAL, amount + amount * RATE / 100)
