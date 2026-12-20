def add_item(item, basket=[]):
    basket.append(item)
    return basket


print(add_item("apple"))
print(add_item("bread"))


def add_item_safe(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket


print(add_item_safe("apple"))
print(add_item_safe("bread"))
