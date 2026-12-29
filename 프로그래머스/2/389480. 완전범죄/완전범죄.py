from collections import deque

def dfs(arr, i, newn, newm):
    state = (len(arr), i, newn, newm)
    
    if state in visited:
        return
    
    visited.add(state)
    
    a, b = arr.popleft()
    
    if not arr: # arr 다 돌아서 끝까지 옴
        if (i and newm - b <= 0) or (not i and newn - a <= 0):
            return
        
        if i:
            newm -= b
        else:
            newn -= a
        ans = x - newn
        result.append(ans)
        return
    
    # i 1일때. -> b 마이너스
    if i:
        newm -= b
        
        if newm <= 0: return
        
        dfs(arr.copy(), 0, newn, newm)
        dfs(arr.copy(), 1, newn, newm)
    
    
    else:
        newn -= a
        
        if newn <= 0: return
        
        dfs(arr.copy(), 0, newn, newm)
        dfs(arr.copy(), 1, newn, newm)
    
    
    return result

def solution(info, n, m):
    answer = 0
    global x; global result; global visited;
    x = n; result = []; visited = set()
    
    if len(info) == 1:
        if info[0][1] < m: return 0
        elif info[0][0] < n : return info[0][0]
        else: return -1
    
    info.sort()
    
    arr1 = deque(info)
    arr2 = deque(info)
    
    result1 = dfs(arr1, 0, n, m)
    result = []
    result2 = dfs(arr2, 1, n, m)
    
    answer = (result1 or []) + (result2 or [])
    if answer: 
        answer = min(answer)
    
    if not result1 and not result2: return -1
    
    return answer