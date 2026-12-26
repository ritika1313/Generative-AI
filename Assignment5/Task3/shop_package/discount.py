price = [300,400,900,120000,500]

discount = 50

def apply_discount():
    for i in price:
        ans = i + (i * discount) / 100
    return ans
apply_discount()


flat_dis = 50
def flat_discount():
    for i in price:
        ans = i - (i * flat_dis) / 100
    return ans
flat_discount()