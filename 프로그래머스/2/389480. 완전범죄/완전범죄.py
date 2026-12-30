def solution(info, n, m):
    dp = [float("inf")] * n
    dp[0] = 0
    
    for a, b in info:
        next_dp = [float("inf")] * n
        
        for i in range(n):
            if dp[i] >= m:
                continue
            
            # A가 훔치는 경우
            if i + a < n:
                # 서로 다른 탐색 경로에서 A의 누적 흔적이 동일해질 수 있다.
                # min을 통해 B도 최솟값으로 유지.
                next_dp[i + a] = min(next_dp[i+a], dp[i])
            
            # B가 훔치는 경우
            if dp[i] + b < m:
                # 이미 계산된 B의 최소 흔적과 비교해서 지금 새로 훔친게 더 적은지 비교한다.
                next_dp[i] = min(next_dp[i], dp[i] + b)
                
        dp = next_dp
    
    # A와 B 모두 잡히지 않으면서 A의 흔적이 최소가 되는 값
    for i in range(n):
        if dp[i] < m:
            return i
    
    return -1