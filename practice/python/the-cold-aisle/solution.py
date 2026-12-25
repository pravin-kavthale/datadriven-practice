def nth_highest_level(readings, n):
    
    s = set(readings)
    s = list(s)
    s.sort(reverse= True)    
    if len(s)< n:
        return None
    else:
        return s[n-1]
    
    
    
    
    return
