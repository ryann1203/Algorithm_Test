def solution(N, stages):
    answer = []
    top = [0 for _ in range(N+1)]
    prefix = [0 for _ in range(N+1)]
    fraction = []
    
    # 정확히 그 값 몇 개 있는지 세기
    for i in range(N+1):
        top[i] = stages.count(i+1)
        
    # 누적합 구하기
    for i in range(len(top)):
        prefix[i] = sum(top[i:N+1])
        
    for i in range(N):
        # 만약 마지막 단계에 도달한 사람 없으면 0
        if prefix[i] == 0:
            fraction.append((0, i+1))
            continue
            
        fraction.append((top[i]/prefix[i], i+1))

    fraction.sort(key=lambda x: (-x[0], x[1]))

    for f in fraction:
        answer.append(f[1])
    
    return answer