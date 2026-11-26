discounts = []

def dfs(users, index, emoticons, max_visit, max_price):
    
    visit = 0
    price = 0
    
    if index == len(emoticons): # 길이가 다 옴. 그럼 이제 계산해야함.
        for user in users:
            check = 0
            
            for d,e in zip(discounts, emoticons):
                checknum = e * (100 - d)/100 # 할인된 값.
                
                if d >= user[0]: # 더 크게 할인함.
                    check += checknum
                
            if check >= user[1]: # 한도 초과. -> 가입자 증가
                visit += 1
                    
            else: # 한도 안 넘음.
                price += check
                    
    
        if visit > max_visit: # 가입자 수 늘어났으면 이걸로 채택.
            max_visit = visit
            max_price = price
        
        elif visit == max_visit and price > max_price: # 가입은 아니지만 구매비용 늘어났으면 업그레이드.
            max_price = price
            
        return (max_visit, max_price)
        
    for rate in [10, 20, 30, 40]:
        discounts.append(rate)
        max_visit, max_price = dfs(users, index+1, emoticons, max_visit, max_price)
        discounts.pop()
        
    return (max_visit, max_price)
        

def solution(users, emoticons):
    max_visit, max_price = dfs(users, 0, emoticons, 0, 0)
    
    return [max_visit, max_price]