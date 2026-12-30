def longest_span(adjustments, target):
    left = 0
    right = 0
    maximum= 0
    Sum= 0
    
    if target <= 0:
        target = 0-target
        for i,num in enumerate(adjustments):
            adjustments[i] = 0-num
            
    while right < len(adjustments):
        Sum += adjustments[right]
        if Sum > target:
            if right == 0:
                left = right+1
            else:
                left = right
            right =  left
            Sum=adjustments[right]   
        elif Sum  ==  target:
            maximum =  max(maximum,right-left+1)
        right += 1
        
    return maximum
