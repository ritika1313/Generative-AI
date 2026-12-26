price = [300,400,900,120000,500]

def calculate_total():
    sum = 0
    for i in price:
        sum += i
    return sum


tax = 5
def apply_tax():
    total_after_tax = 0
    for i in price:
        ans = i + (i * tax) / 100
        total_after_tax += ans
print("Total amount:",calculate_total())
print("Prices after applying tax: ")

apply_tax()