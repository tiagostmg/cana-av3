def selection_sort_greedy(arr):
    n = len(arr)

    for i in range(n - 1):
        idx_menor = i

        # escolha gulosa: pegar o menor do subarray arr[i...n]
        for j in range(i + 1, n):
            if arr[j] < arr[idx_menor]:
                idx_menor = j

        # troca
        arr[i], arr[idx_menor] = arr[idx_menor], arr[i]