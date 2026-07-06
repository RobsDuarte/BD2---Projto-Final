from connection import *
from generator import *

def inserir_evento(quantidade):    
    dados = [gerar_evento(i + 1) for i in range(quantidade)]
    eventos.insert_many(dados)
    print(f"Adicição de {quantidade} eventos realizada com sucesso.")