def solution(picks, minerals):
    answer = 0
    min_now = 1000000
    picks2 = picks.copy()
    
    dic = {
        "diamond": (1,5,25),
        "iron": (1,1,5),
        "stone": (1,1,1)
    }
    
    def dfs(index, i, adding, picks2, min_now):
        picks2[i] -= 1
        m = minerals[index : index+5]
        
        if index >= len(minerals): # 시작 범위가 벗어나면 나온다.
            return adding    
        
        for mins in m: # 5바퀴를 돈다.
            adding += dic[mins][i]
            
        if sum(picks2) == 0:
            return adding
        
        for i in range(3):
            if picks2[i]:
                now = dfs(index+5, i, adding, picks2.copy(), min_now)
                min_now = min(min_now, now)

        return min_now
    
    
    
    for i in range(3):
        index = 0
        adding = 0
        
        if picks2[i]:
            now = dfs(index, i, adding, picks2.copy(), min_now)
            min_now = min(min_now, now)
    
    answer = min_now
    
    return answer