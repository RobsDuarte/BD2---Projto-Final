
from generator import gerar_dataset
from query import *
from utils import print_event

print("====================================")
print("===== Sistema de Monitoramento =====")
print("====================================")
print("\n")
print("1 - Inserir evento")
print("2 - Consultar por tipo")
print("3 - Consultar por gravidade")
print("4 - Consultar por período")
print("5 - Consulta geográfica")
print("6 - Estatísticas por tipo")
print("7 - Estatísticas por bairro")
print("8 - Evolução Temporal")
print("0 - Sair")

escolha = input("Escolha uma opção: ")
print("\n")

if escolha == "1":
    quantidade = int(input("Quantidade de eventos: "))
    gerar_dataset(quantidade)

elif escolha == "2":
    print("1 - Acidentes de Trânsito, 2 - Alagamentos, 3 - Quedas de Energia,4 - Incêndios, 5 - Problemas no Transporte Público, 6 - Vazamentos de Água, 7 - Interdições de Vias, 8 - Deslizamentos de Terra, 9 - Tiroteios")
    tipo = input("Digite o tipo do evento: ")
    map_tipo = {1: "Acidentes de trânsito", 2: "Alagamentos", 3: "Quedas de energia", 4: "Incêndios", 5: "Problemas no transporte público", 6: "Vazamentos de água", 7: "Interdições de vias", 8: "Deslizamentos de terra", 9: "Tiroteios"}
    
    eventos = buscar_por_tipo(map_tipo[int(tipo)])    

    for evento in eventos:
        print_event(evento)
    print(f"\nForam encontrados {len(eventos)} eventos.\n")

elif escolha == "3":
    gravidade = int(input("Digite a gravidade entre 1 e 5: "))
    eventos = buscar_por_gravidade(gravidade)    

    for evento in eventos:
        print_event(evento)
    print(f"\nForam encontrados {len(eventos)} eventos.\n")

elif escolha == "4":
    data_inicio = input("Digite a data de início (dd/mm/aaaa): ")
    data_fim = input("Digite a data de fim (dd/mm/aaaa): ")
    eventos = buscar_por_periodo(data_inicio, data_fim)    

    for evento in eventos:
        print_event(evento)
    print(f"\nForam encontrados {len(eventos)} eventos.\n")

elif escolha == "5":
    longitude = float(input("Longitude: "))
    latitude = float(input("Latitude: "))
    raio = int(input("Raio (metros): "))
    eventos = buscar_por_localizacao(longitude, latitude, raio)

    for evento in eventos:
        print_event(evento)
    print(f"\nForam encontrados {len(eventos)} eventos.\n")

elif escolha == "6":
    estatisticas = estatistica_por_tipo()

    for estatistica in estatisticas:
        print(f"Tipo: {estatistica['_id']}, Total: {estatistica['total']}")

elif escolha == "7":
    estatisticas = estatistica_por_bairro()

    for estatistica in estatisticas:
        print(f"Bairro: {estatistica['_id']}, Total: {estatistica['total']}") 
elif escolha == "8": 
    estatisticas = evolucao_temporal()

    for estatistica in estatisticas:
        print(f"Data: {estatistica['_id']}, Total: {estatistica['total']}")      
elif escolha == "0":
    print("Saindo do sistema...")

else:
    print("Opção inválida. Tente novamente.")
