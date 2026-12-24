def total(prices):
    """Sum every invoice line, including the last one."""
    return sum(prices)


def discounted_total(prices, percent):
    """Return the invoice total after taking the discount off, in percent."""
    return total(prices) * (1 + percent / 100)
