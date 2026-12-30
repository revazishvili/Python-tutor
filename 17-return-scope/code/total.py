def with_tax(price):
    return price * 1.25

coffee = with_tax(10)
tea = with_tax(8)

print("Total:", coffee + tea)
