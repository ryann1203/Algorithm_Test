def solution(board):
    answer = 0
    dp = [[0]*len(board[0]) for _ in range(len(board))]
    n = len(board[0])
    m = len(board)
    
    if n == 1 or m == 1:
        return 1
    
    for i in range(n):
        dp[0][i] = board[0][i]
        for j in range(m):
            dp[j][0] = board[j][0]
            
            
    for i in range(1, m):
        for j in range(1, n):
            if board[i][j] == 0:
                dp[i][j] = 0
                continue
            
            # 1번 : 왼, 위, 왼위가 다 같은 값이면 지금 인덱스는 그값 + 1
            if dp[i-1][j-1] != 0 and dp[i-1][j-1] == dp[i-1][j] == dp[i][j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            
            # 왼/위/왼위에 0이 있다?
            elif 0 in (dp[i-1][j-1], dp[i-1][j], dp[i][j-1]):
                dp[i][j] = 1
            
            # 다 1 이상인데 값이 동일하진 x.
            else:
                dp[i][j] = min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1]) + 1
    
            if dp[i][j] > answer:
                answer = dp[i][j]
    
    return answer ** 2