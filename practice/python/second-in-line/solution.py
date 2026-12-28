def odd_positions(items):
    result = []
    for i,v in enumerate(items):
        if i%2 != 0:
            result.append(v)
    return result
