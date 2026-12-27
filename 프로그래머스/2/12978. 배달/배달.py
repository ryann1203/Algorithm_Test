import heapq

def solution(N, road, K):
    answer = 0
    
    dic = {i: [] for i in range(1, N+1)}
    for r in road:
        dic[r[0]].append((r[1], r[2]))
        dic[r[1]].append((r[0], r[2]))
        
    visited = [False for _ in range(N+1)]
    # 1번과 연결된 최소 cost 저장하는 배열.
    board = [float("inf") for _ in range(N+1)]
    board[1] = 0
    
    heap = []
    heapq.heappush(heap, (0,1)) # 누적 비용 0, 노드번호 1

    # 이제 heap에 뭐 넣을때마다 최소 힙으로 정렬됨.
    while heap:
        cost, start = heapq.heappop(heap)
        # pop 했을 때 방문처리해야함. 그리고 pop된거에서 더 갈 수 있는게 있다면 업뎃해야함.
        # 만약 이미 방문했던거라면 pass! -> do while문을 이렇게 할 수 있구나.
        if visited[start]:
            continue
        
        visited[start] = True

        # 새로운 노드가 풀렸으니, 새로 갈 수 있는 루트를 탐색한다.
        for s in dic[start]:
            # 지금 board에 있는 값보다 cost와 새로운 길을 더한 값이 더 작다면
            if cost + s[1] < board[s[0]] :
                board[s[0]] = cost + s[1]
                # 갱신이 되었다면 heap에 넣는다.
                heapq.heappush(heap, (board[s[0]], s[0]))
    
    for x in board:
        if x <= K:
            answer += 1

    return answer