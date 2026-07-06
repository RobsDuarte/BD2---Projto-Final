from connection import eventos
from datetime import datetime

def buscar_por_gravidade(gravidade_minima):
    resultados = eventos.find({
        "gravidade":{
            "$gte": gravidade_minima
        }
    })
    return list(resultados)


def buscar_por_tipo(tipo):
    resultados = eventos.find({"tipo": {
            "$regex": f"^{tipo}$",
            "$options": "i"
        }})
    return list(resultados)

def buscar_por_periodo(data_inicio, data_fim):

    inicio = datetime.strptime(data_inicio, "%d/%m/%Y")
    fim = datetime.strptime(data_fim, "%d/%m/%Y")

    resultado = eventos.find({
        "dataHora": {
            "$gte": inicio,
            "$lte": fim
        }
    })

    return list(resultado)

def buscar_por_localizacao(longitude, latitude, raio):

    resultado = eventos.find({

        "localizacao": {
            "$near": {
                "$geometry": {
                    "type": "Point",
                    "coordinates": [longitude, latitude]
                },
                "$maxDistance": raio
            }
        }
    })

    return list(resultado)


def estatistica_por_tipo():
    pipeline = [
        {  # esta juntando documentos semelhantes com base no campo "tipo"
            "$group": {
                "_id": "$tipo",
                "total": {"$sum": 1}
            }
        },
        {
            "$sort": {"total": -1}
        }
    ]
    return list(eventos.aggregate(pipeline))

def estatistica_por_bairro():
    pipeline = [
        {  # esta juntando documentos semelhantes com base no campo "bairro"
            "$group": {
                "_id": "$bairro",
                "total": {"$sum": 1}
            }
        },
        {
            "$sort": {"total": -1}
        }
    ]
    return list(eventos.aggregate(pipeline))

def evolucao_temporal():
    pipeline = [
        {
            "$group": {
                "_id": {
                    "$dateToString": {
                        "format": "%d/%m/%Y",
                        "date": "$dataHora"
                    }
                },
                "total": {"$sum": 1}
            }
        },
        {
            "$sort": {
                "_id": 1
            }
        }
    ]
    return list(eventos.aggregate(pipeline))