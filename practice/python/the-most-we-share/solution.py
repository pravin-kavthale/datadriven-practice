def highest_common_factor(first, second):
    first = abs(first)
    second = abs(second)
    
    if first == 0 or second == 0:
        return first if second == 0 else second
    while first % second !=0:
        minimum = min(first,second)
        maximum = max(first,second)
        second= maximum % minimum
        first =minimum
    return second
        
        
        
