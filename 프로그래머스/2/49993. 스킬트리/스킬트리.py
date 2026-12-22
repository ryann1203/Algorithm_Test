def solution(skill, skill_trees):
    answer = 0
    arr = []
    
    for s in skill_trees:
        new = ''
        for ss in s:
            if ss in skill:
                new += ss
                
        arr.append(new)
    
    print(arr)
    
    for arrs in arr:
        if arrs in skill and arrs.startswith(skill[0]):
            answer += 1
        if arrs == '':
            answer += 1
    
    return answer