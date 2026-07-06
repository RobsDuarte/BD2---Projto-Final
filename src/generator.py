from faker import Faker
from random import choice, randint, uniform
from datetime import datetime, timedelta
from connection import eventos


fake = Faker("pt-BR")

tipos = [
    "Acidentes de trânsito",
    "Alagamentos",
    "Quedas de energia",
    "Incêndios",
    "Problemas no transporte público",
    "Vazamentos de água",
    "Interdições de vias",
    "Deslizamentos de terra",
    "Tiroteios"
]
   
bairros = [
    "Centro",
    "Copacabana",
    "Leme",
    "Ipanema",
    "Leblon",
    "Botafogo",
    "Flamengo",
    "Laranjeiras",
]

status = ["Aberto", "Em andamento", "Resolvido", "Fechado"]


def gerar_evento(numero):
    data = datetime.now() - timedelta(days=randint(0, 365))

    return {

        "idEvento": f"EVT{numero:06d}",

        "tipo": choice(tipos),

        "descricao": fake.sentence(),

        "dataHora": data,

        "gravidade": randint(1,5),

        "status": choice(status),

        "bairro": choice(bairros),

        "cidade": "Rio de Janeiro",

        "localizacao": {

            "type": "Point",
            "coordinates":
            [
                uniform(-43.5, -43.0),
                uniform(-23.0, -22.5)                               
            ]
        },

        "reportante": {

            "tipo": choice(["Cidadao","Sensor IoT"]),

            "identificador": fake.uuid4()

        }

    }

def gerar_dataset(quantidade):
    lista=[]
    for i in range(quantidade):
        lista.append(gerar_evento(i+1))    
    eventos.insert_many(lista)
    print(f"{quantidade} eventos inseridos.")

def apagar_base():
    eventos.delete_many({})
    print("Base de dados apagada.")

if __name__ == "__main__":
    apagar_base()