def solution(board, moves):
    answer = 0
    stack = []
    check = [False for _ in range(len(moves))]
    
    for m in moves:
        for b in board:
            if b[m-1]:
                # 만약 새로 들어오는 애가 마지막 애랑 같다면 -> 
                # 첨 본 마지막 애. +2 해야함
                if stack and stack[-1] == b[m-1]: 
                    print(b[m-1])
                    print(stack[-1])
                    answer += 2
                    b[m-1] = 0
                    stack.pop() # 이럼 append 안해도되고 그냥 마지막 pop.
                
                else: 
                    stack.append(b[m-1])
                    b[m-1] = 0
                    
                break
    
    return answer