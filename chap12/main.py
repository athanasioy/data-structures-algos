def bubble_sort(S):
    for i in range(len(S)):
        for j in range(i+1, len(S)):
            if S[i] < S[j]:
                print(f"swap indexes {i}, {j} | {S[i]}, {S[j]}")
                S[j], S[i] = S[i], S[j]

        print(S)



q = [1,4,-2,43,2,99,103,234,-3]
print(q)
bubble_sort(q)
