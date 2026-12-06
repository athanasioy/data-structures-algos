def bubble_sort(S):
    for i in range(len(S)):
        for j in range(i+1, len(S)):
            if S[i] > S[j]:
                #print(f"swap indexes {i}, {j} | {S[i]}, {S[j]}")
                S[j], S[i] = S[i], S[j]

    print(S)

def insertion_sort(S):
    for i in range(1,len(S)):
        j = i
        while j > 0 and S[j] < S[j-1]:
            S[j-1], S[j] = S[j], S[j-1]
            j-=1

    print(S)
   

q = [1,4,-2,43,2,99,103,234,-3]
print(q)
bubble_sort(q.copy())
insertion_sort(q.copy())


