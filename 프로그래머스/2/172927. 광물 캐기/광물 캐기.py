from collections import deque

def dfs(arr, i, ans, deq, picks2):
    while arr:
        cost = 1
        now = arr.popleft()
    
        if now == "diamond":
            if i == 1:
                cost = 5
            elif i == 2:
                cost = 25
        
            ans += cost
        
        elif now == "iron":
            if i == 2:
                cost = 5
        
            ans += cost
                
        elif now == "stone":
            ans += cost
    
    arr = deque()
    now_min = 1000000
    
    if not deq or not sum(picks2):
        return ans
    
    for i in range(5):
        if deq:
            arr.append(deq.popleft()) # 이번 턴에서 따져볼 5개의 원소
    
    # 첫 턴에서 dfs를 호출해보기.
    for i in range(3):
        if picks2[i]: # 곡괭이 남아있으면 그걸로 dfs 호출해보기.
            next_picks = picks2.copy()
            next_picks[i] -= 1
        
            new_ans = dfs(arr.copy(), i, ans, deq.copy(), next_picks) # i번째 요소가 지금 곡괭이.
            
            # 지금 최댓값이랑 new_ans 중에 작은 애가 저장됨
            now_min = min(now_min, new_ans)

    return now_min        

def solution(picks, minerals):
    answer = 0
    deq = deque(minerals)
    picks2 = picks.copy()
    # 5개씩 써야함.
    
    now_min = 1000000
    arr = deque()
        
    for i in range(5):
        if deq:
            arr.append(deq.popleft()) # 이번 턴에서 따져볼 5개의 원소
    
    # 첫 턴에서 dfs를 호출해보기.
    for i in range(3):
        if picks2[i]: # 곡괭이 남아있으면 그걸로 dfs 호출해보기.
            next_picks = picks2.copy()
            next_picks[i] -= 1
            
            new_ans = dfs(arr.copy(), i, 0, deq.copy(), next_picks)
            
            # 지금 최댓값이랑 new_ans 중에 작은 애가 저장됨
            now_min = min(now_min, new_ans)

            
    return now_min

    