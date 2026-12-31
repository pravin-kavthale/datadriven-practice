def summarize_numbers(nums):
    
    
    result = {}
    
    if len(nums) ==0:
        return {"mean":None,"median":None,"modes":[]}
    
    nums.sort()
    if len(nums)%2==0:
        median = (nums[(len(nums)//2)]+nums[(len(nums)//2)-1])/2
    else:
        median = nums[(len(nums)//2)]
    result['median'] = median
    freq= {}
    mean =0
    for num in nums:
        mean +=num
        freq[num]= freq.get(num,0)+1
    
    mean = mean/len(nums)
    maximum=0
    mode= []
    for k,v in freq.items():
        if v>maximum:
            maximum = v
            mode=[k]
        elif v==maximum:
            mode.append(k)
        
    result['mean']=mean
    result['modes']=mode
        
    return result
    
    
    
    return
