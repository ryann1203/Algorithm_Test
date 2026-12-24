def solution(N, stages):
    answer = []
    arr = []
    # 각 단계에 몇 명이 있는가
    count = [0 for _ in range(N+2)]
    # reached는 stages의 길이 -> 사람들의 길이
    reached = len(stages)
    
    for s in stages:
        # stages의 각 단계에 +1 해주기
        count[s] += 1
    
    for i in range(1, N+1):
        if reached <= 0: 
            arr.append((0, i))
            continue
            
        arr.append((count[i] / reached, i))
        reached -= count[i]
        
    arr.sort(key = lambda x: (-x[0], x[1]))
    
    for i in range(len(arr)):
        answer.append(arr[i][1])

    return answer