price = [7,1,5,3,6,4]

v = price[0]
for i in price:
    if v>i:
        v = i
        index = price.index(i)

print(v,index)

profit = []
for i in range(index+1 , len(price)):
    pr = price[i] -v
    profit.append(pr)

print(max(profit))


min = 0
