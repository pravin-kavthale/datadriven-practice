def is_rotation(pattern, other):
    n = len(pattern)
    if n!= len(other):
        return False
    
    if pattern == other:
        return True
    
    pattern= pattern+pattern
    l = 0
    r = n
    
    while r < 2*n:
        if pattern[l:r] == other:
            return True
        else:
            l+=1
            r+=1
    return False
        
    
            
    
    return 
