def merge_sort_dp(arr):
    """
    Ordena um array usando uma abordagem iterativa (bottom-up),
    similar à tabulação em Programação Dinâmica.
    """
    n = len(arr)

    # 'width' é o tamanho do subproblema atual.
    # Começamos resolvendo para subarrays de tamanho 1, depois 2, 4, 8...
    width = 1

    while width < n:
        # Itera pelo array em blocos de tamanho 2 * width
        for i in range(0, n, 2 * width):
            # Definimos os índices dos dois subarrays a serem mesclados
            left = i
            mid = min(i + width, n)
            right = min(i + 2 * width, n)
          
            # Se houver algo para mesclar (mid < right), fazemos o merge
            if mid < right:
                merge(arr, left, mid, right)

        # O tamanho do subproblema dobra a cada iteração (tabulação)
        width *= 2
    return arr

def merge(arr, left, mid, right):
    """
    Função auxiliar para mesclar duas sublistas ordenadas:
    arr[left:mid] e arr[mid:right]
    """

    # Criação de cópias temporárias dos subarrays (Custo de espaço O(n))
    left_part = arr[left:mid]
    right_part = arr[mid:right]

    i = 0 # Índice para left_part
    j = 0 # Índice para right_part
    k = left # Índice para arr principal

    # Compara e insere o menor elemento de volta no array original
    while i < len(left_part) and j < len(right_part):

        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]
            i += 1
        else:
            arr[k] = right_part[j]
            j += 1
        k += 1

    # Se sobrarem elementos na esquerda
    while i < len(left_part):
        arr[k] = left_part[i]
        i += 1
        k += 1

    # Se sobrarem elementos na direita
    while j < len(right_part):
        arr[k] = right_part[j]
        j += 1
        k += 1


# --- Teste do Algoritmo ---
if __name__ == "__main__":
    lista = [12, 11, 13, 5, 6, 7, 99, 2, 1]
    print(f"Original: {lista}")
    ordenada = merge_sort_dp(lista)
    print(f"Ordenada: {ordenada}")