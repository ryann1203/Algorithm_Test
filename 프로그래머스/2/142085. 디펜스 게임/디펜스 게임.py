import heapq

def solution(n, k, enemy):
    answer = 0
    heap = []
    
    if k >= len(enemy):
        return len(enemy)
    
    for idx, e in enumerate(enemy):
        if n - e >= 0: # 병사로 막을 수 있으면 막는다.
            n -= e
            heapq.heappush(heap, -e)
            continue
        
        # n에서 e를 뺐더니 음수라면 -> k 있으면 지금꺼 push하고 k 써야함.
        else:
            if k > 0:
                n -= e
                heapq.heappush(heap, -e)
            
                use_k = -heapq.heappop(heap) # 가장 큰 값을 k 사용
                k -= 1
                n += use_k # k 썼으니까 다시 올린다.
                
            # 남은 쿠폰도 없음. -> 쩔 수 없이 끝.
            else:
                return idx
            
    # 만약 쿠폰 부족한데 다 막아서 반복문 다 돌았다 -> len(enemy)만큼 반환
    return len(enemy)