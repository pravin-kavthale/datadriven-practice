def final_position(program):
    result = 0
    for line in program.splitlines():
        if not line.strip():
            continue
        command = line.split()
        if command[0]=='DOWN':
            result -= int(command[1])
        else:
            result += int(command[1])
        
    return result
