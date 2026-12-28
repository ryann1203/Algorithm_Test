def dfs(c, visited, cards):
    visited[c] = True
    
    # 만약 다음 친구가 이미 방문한 애라면
    if visited[cards[c-1]]:
        return 1
    
    ans = dfs(cards[c-1], visited, cards) + 1
    
    return ans

def solution(cards):
    answer = 1
    visited = [False for _ in range(len(cards)+1)]
    visited[0] = True
    arr = []
    
    for idx, c in enumerate(cards):
        if idx + 1 == c: # 번호랑 순서 같으면 1만 저장하고 다음으로.
            visited[idx+1] = True
            arr.append(1)
            continue
        
        # 이제 번호랑 순서 다른애들임.
        if not visited[idx+1]:
            # dfs 반환된 개수들은 저장
            arr.append(dfs(c, visited, cards))

    if len(arr) == 1:
        return 0
    
    arr.sort(reverse = True)
    answer = arr[0] * arr[1]
    
    return answer