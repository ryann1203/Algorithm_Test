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
                next_dp[i + a] = min(next_dp[i+a], dp[i])
            
            # B가 훔치는 경우
            if dp[i] + b < m:
                next_dp[i] = min(next_dp[i], dp[i] + b)
        dp = next_dp
        
    for i in range(n):
        if dp[i] < m:
            return i
    
    return -1