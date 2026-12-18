def solution(picks, minerals):
    
    costs = {
        "diamond": (1, 5, 25),
        "iron": (1, 1, 5),
        "stone": (1, 1, 1)
    }
    
    def dfs(index, tools):
        # index = 다음에 캐기 시작할 광물의 위치
        # tools = 현재 남아 있는 곡괭이 개수
        # 반환값 = 여기서 끝까지 캐는 데 필요한 최소 피로도
    
        # index가 minerals 길이 넘어감(다 돎), 또는 tools가 다 0 -> 곡괭이 없음!
        if index >= len(minerals) or sum(tools)==0:
            return 0
        
        min_cost = 1000000
        
        # 이번 곡괭이로 캘 최대 5개의 광물
        # 남은 광물이 5개보다 적으면 남은 만큼만 가져옴
        group = minerals[index: index + 5]

        # 곡괭이 3개 돌기
        for pick in range(3):
            # 그 곡괭이 없으면 선택 불가
            if tools[pick] == 0:
                continue
            
            # 이번 턴에 tools에서 마이너스하는건 복사한 애로 해야함.
            next_picks = tools.copy()
            next_picks[pick] -= 1
            
            # 이번 구간의 광물을 하나씩 확인하며 피로도 누적
            current_cost = 0
            # 5개 묶음 돌면서 지금 상황의 cost값을 더함.
            for mineral in group:
                cost = costs[mineral][pick]
                current_cost += cost
            
            # 다음 단계의 next_cost는 dfs 호출로 진행
            next_cost = dfs(index + 5, next_picks)
            
            # dfs 다 끝나서 돌아왔을 때, 지금 min_cost 값과 비교. current_cost랑 dfs 다 끝나고 돌아온 애 합한 값과 비교
            min_cost = min(min_cost, current_cost + next_cost)
            
        
        return min_cost
    
    return dfs(0, picks)

