import time
from connection import eventos
from generator import gerar_evento
from query import *
def teste_insercao(quantidade):

    # Limpa a base de dados antes de inserir novos registros
    eventos.delete_many({})

    dados = [gerar_evento(i + 1) for i in range(quantidade)]

    inicio = time.perf_counter()

    eventos.insert_many(dados)

    fim = time.perf_counter()

    tempo = fim - inicio

    print(f"\nInserção de {quantidade} registros")
    print(f"Tempo: {tempo:.3f} segundos")

    return tempo

def benchmark_tipo():

    inicio = time.perf_counter()

    buscar_por_tipo("Alagamento")

    fim = time.perf_counter()

    print(f"Consulta por tipo: {(fim-inicio):.6f} segundos")

def benchmark_periodo():

    inicio = time.perf_counter()

    buscar_por_periodo("01/01/2025", "31/12/2026")

    fim = time.perf_counter()

    print(f"Consulta por período: {(fim-inicio):.6f} segundos")

def benchmark_geografico():

    inicio = time.perf_counter()

    buscar_por_localizacao(-43.17, -22.90, 5000)

    fim = time.perf_counter()

    print(f"Consulta geográfica: {(fim-inicio):.6f} segundos")


if __name__ == "__main__":

    for quantidade in [1000, 50000, 100000]:

        print("=" * 50)

        teste_insercao(quantidade)

        benchmark_tipo()

        benchmark_periodo()

        benchmark_geografico()