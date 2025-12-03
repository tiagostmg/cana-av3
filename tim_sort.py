MIN_RUN = 32 # Define o tamanho mínimo de uma 'run' para o Timsort.

# Calcula o comprimento mínimo de uma 'run' (mantido pequeno aqui para demonstração)
def calcular_min_run(n):
    r = 0 # Inicializa um bit de carry para arredondamento
    while n >= MIN_RUN: # Enquanto n for maior ou igual ao MIN_RUN
        r |= n & 1 # Adiciona o bit menos significativo de n a r (se for 1)
        n >>= 1 # Desloca n um bit para a direita (divide por 2)
    return n + r # Retorna n mais o carry, garantindo que o min_run seja entre MIN_RUN/2 e MIN_RUN
                  # e que n seja aproximadamente uma potência de 2.

# Ordenação por inserção para pequenas seções
def ordenacao_por_insercao(arr, esquerda, direita):
    # Itera do segundo elemento até o final da sub-array
    for i in range(esquerda + 1, direita + 1):
        chave = arr[i] # Armazena o elemento atual a ser inserido
        j = i - 1 # Inicializa o índice para comparar com os elementos anteriores
        # Move os elementos maiores que a chave uma posição à frente
        while j >= esquerda and arr[j] > chave:
            arr[j + 1] = arr[j] # Desloca o elemento para a direita
            j -= 1 # Move para o próximo elemento à esquerda
        arr[j + 1] = chave # Insere a chave na sua posição correta

# Mescla duas sub-arrays ordenadas [l..m] e [m+1..r]
def mesclar(arr, l, m, r):
    # Cria sub-arrays temporárias para as duas metades
    esquerda_arr = arr[l:m+1] # Sub-array da esquerda
    direita_arr = arr[m+1:r+1] # Sub-array da direita
    i = j = 0 # Índices para percorrer as sub-arrays temporárias
    k = l # Índice para colocar os elementos de volta no array original
    # Mescla as duas sub-arrays de volta no array principal
    while i < len(esquerda_arr) and j < len(direita_arr):
        if esquerda_arr[i] <= direita_arr[j]: # Compara elementos das duas sub-arrays
            arr[k] = esquerda_arr[i] # Coloca o menor elemento no array principal
            i += 1 # Avança no array da esquerda
        else:
            arr[k] = direita_arr[j] # Coloca o menor elemento no array principal
            j += 1 # Avança no array da direita
        k += 1 # Avança no array principal
    # Copia os elementos restantes da sub-array da esquerda, se houver
    while i < len(esquerda_arr):
        arr[k] = esquerda_arr[i]
        i += 1
        k += 1
    # Copia os elementos restantes da sub-array da direita, se houver
    while j < len(direita_arr):
        arr[k] = direita_arr[j]
        j += 1
        k += 1

# Detecta uma 'run' ascendente/descendente começando no índice "inicio"
def encontrar_run(arr, inicio, n):
    fim = inicio + 1 # Inicializa o fim da run
    if fim == n: return fim # Se o array tiver apenas um elemento, a run é ele mesmo
    if arr[fim] < arr[inicio]: # Verifica se a run é descendente
        # Run descendente: continua enquanto os elementos diminuem
        while fim < n and arr[fim] < arr[fim - 1]:
            fim += 1
        arr[inicio:fim] = reversed(arr[inicio:fim]) # Inverte a run descendente para torná-la ascendente
    else:
        # Run ascendente: continua enquanto os elementos aumentam ou são iguais
        while fim < n and arr[fim] >= arr[fim - 1]:
            fim += 1
    return fim # Retorna o índice do final da run (exclusivo)

# Função principal do Timsort
def timsort(arr):
    n = len(arr) # Obtém o tamanho do array
    min_run = calcular_min_run(n) # Calcula o tamanho mínimo da run
    runs = [] # Lista para armazenar as runs (tuplas de (início, fim))

    i = 0 # Inicializa o índice de início para encontrar runs
    while i < n: # Percorre o array para encontrar e processar runs
        fim_run = encontrar_run(arr, i, n) # Encontra o final da run atual
        comprimento_run = fim_run - i # Calcula o comprimento da run

        # Se a run for menor que min_run, estende-a e ordena com inserção
        if comprimento_run < min_run:
            fim_insercao = min(i + min_run, n) # Define o limite para a ordenação por inserção
            ordenacao_por_insercao(arr, i, fim_insercao - 1) # Aplica ordenação por inserção
            fim_run = fim_insercao # Atualiza o fim da run após a inserção

        runs.append((i, fim_run)) # Adiciona a run processada à lista de runs
        i = fim_run # Move o índice para o início da próxima run

        # Mescla runs adjacentes enquanto as condições de Timsort forem atendidas
        # O Timsort real usa uma pilha e regras mais complexas para garantir eficiência.
        # Esta é uma simplificação para demonstração.
        while len(runs) > 1: # Enquanto houver pelo menos duas runs na pilha
            # Pega as duas últimas runs da pilha
            l1, r1 = runs[-2] # Segunda run da pilha
            l2, r2 = runs[-1] # Última run da pilha
            len1, len2 = r1 - l1, r2 - l2 # Calcula os comprimentos das runs

            # Condições para mesclar (simplificadas):
            # Se a run anterior for menor ou igual à atual, mescla
            if len1 <= len2:
                mesclar(arr, l1, r1 - 1, r2 - 1) # Mescla as duas runs
                runs.pop() # Remove a última run (l2, r2)
                runs[-1] = (l1, r2) # Atualiza a penúltima run com a nova run mesclada
            else:
                break # Se a condição não for atendida, para de mesclar e espera por mais runs

    # Mescla todas as runs restantes na pilha até que reste apenas uma (o array ordenado)
    while len(runs) > 1:
        l1, r1 = runs[-2] # Pega a penúltima run
        l2, r2 = runs[-1] # Pega a última run
        mesclar(arr, l1, r1 - 1, r2 - 1) # Mescla as duas últimas runs
        runs.pop() # Remove a última run
        runs[-1] = (l1, r2) # Atualiza a penúltima run com a nova run mesclada


if __name__ == "__main__":
    arr = [5, 21, 7, 23, 19, 10, 1, 3, 2] # Array de exemplo para ordenação
    timsort(arr) # Chama a função timsort para ordenar o array
    print(arr) # Imprime o array ordenado
