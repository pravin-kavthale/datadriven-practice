def stock_span(prices: list) -> list:
    if len(prices) ==  0:
        return []
    result = [1]
    
    for i,num in enumerate(prices):
        if i==0:
            continue
        j  = i
        count = 1
        while j>0 and num >= prices[j-1]:
            j-=1
            count +=1
        result.append(count)

    return result
