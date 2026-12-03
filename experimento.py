import random
from busca_ordenacao import busca_sequencial, busca_binaria


random.seed(42)

print("Registros | Sequencial | Binária")

for tamanho in [100, 1000, 10000]:
    itens_ordenados = []
    for codigo in range(1, tamanho + 1):
        itens_ordenados.append({"codigo": codigo})

    itens_embaralhados = itens_ordenados[:]
    random.shuffle(itens_embaralhados)

    total_sequencial = 0
    total_binaria = 0

    for tentativa in range(100):
        codigo = random.randint(1, tamanho)

        posicao, comparacoes = busca_sequencial(itens_embaralhados, codigo)
        total_sequencial += comparacoes

        posicao, comparacoes = busca_binaria(itens_ordenados, codigo)
        total_binaria += comparacoes

    media_sequencial = total_sequencial / 100
    media_binaria = total_binaria / 100

    print(f"{tamanho:>8} | {media_sequencial:>10.1f} | {media_binaria:>7.1f}")
