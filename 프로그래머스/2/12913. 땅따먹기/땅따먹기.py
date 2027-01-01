def solution(land):
    answer = 0
    dp = [[0,0,0,0] for _ in range(len(land))]
    
    for i in range(4):
        dp[0][i] = land[0][i]

    for i in range(1, len(dp)):
        for j in range(4):
            dp[i][j]=land[i][j] + max(dp[i-1][:j] + dp[i-1][j+1:])
            
    answer = max(dp[-1])
    
    return answer