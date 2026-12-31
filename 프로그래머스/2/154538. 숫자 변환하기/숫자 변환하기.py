def solution(x, y, n):
    answer = 0
    dp = [float("inf")] * (y+1)
    dp[x] = 0
    dp[y] = -1
    
    if x == y : return 0
    
    for i in range(x+1, y+1):
        cand = []
        
        if i - n >= x and dp[i - n] != float("inf"):
            cand.append(dp[i - n])
        
        if i - n >= x and i % 2 == 0: # 2로 나뉠때만.
            if dp[i // 2] != float("inf"):
                cand.append(dp[i // 2])
        
        if i - n >= x and i % 3 == 0: # 3으로 나뉠때만.
            if dp[i // 3] != float("inf"):
                cand.append(dp[i // 3])
        
        if cand:        
            dp[i] = min(cand) + 1
            
        if i == y and dp[y] != -1:
            return dp[y]

    return -1