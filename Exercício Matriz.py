matriz_A = []
matriz_B = []
resultado = []
linhas_A = 0
colunas_A = 0 
linhas_B = 0
colunas_B = 0

linhas_A = int(input("Digite o número de linhas da matriz A: "))
colunas_A = int(input("Digite o número de colunas da matriz A: "))

linhas_B = int(input("Digite o número de linhas da matriz B: "))
colunas_B = int(input("Digite o número de colunas da matriz B: "))

# Verifica se as matrizes podem ser multiplicadas (colunas de A == linhas de B)
if colunas_A != linhas_B:
    print("Erro: As matrizes não podem ser multiplicadas.")
    print("O número de colunas da matriz A deve ser igual ao número de linhas da matriz B.")
else:
    # Leitura dos valores da matriz A
    print("\nDigite os valores da matriz A:")
    for i in range(linhas_A):
        linha = []  # Cria uma linha temporária
        for j in range(colunas_A):
            valor = int(input(f"A[{i}][{j}]: "))
            linha.append(valor)
        matriz_A.append(linha)

    # Leitura dos valores da matriz B
    print("\nDigite os valores da matriz B:")
    for i in range(linhas_B):
        linha = []  # Cria uma linha temporária
        for j in range(colunas_B):
            valor = int(input(f"B[{i}][{j}]: "))
            linha.append(valor)
        matriz_B.append(linha)

    # Inicializa a matriz resultado com zeros
    for i in range(linhas_A):
        linha = []
        for j in range(colunas_B):
            linha.append(0)
        resultado.append(linha)

    # Multiplicação das matrizes
    for i in range(linhas_A):
        for j in range(colunas_B):
            for k in range(colunas_A):
                # Soma dos produtos dos elementos das linhas de A e colunas de B
                resultado[i][j] += matriz_A[i][k] * matriz_B[k][j]

    # Exibição do resultado
    print("\nMatriz Resultado (A x B):")
    for linha in resultado:
        print(linha)