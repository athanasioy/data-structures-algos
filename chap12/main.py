def bubble_sort(S):
    for i in range(len(S)):
        for j in range(i+1, len(S)):
            if S[i] > S[j]:
                print(f"swap indexes {i}, {j} | {S[i]}, {S[j]}")
                S[j], S[i] = S[i], S[j]

        print(S)


def insert(sortd:list, elem):
    pos = len(sortd) - 1
    for i in range(len(sortd)-1, 0, -1):
        if elem >= sortd[i]:
            pos = i + 1
            break
    sortd.insert(pos,elem)

def insertion_sort(S):
    pass
    


q = [1,4,-2,43,2,99,103,234,-3]
print(q)
bubble_sort(q)


q2 = [1,4,6,7,33,40,59]
insert(q2,600)
print(q2)
