from pymongo import MongoClient

# Conecta ao MongoDB
client = MongoClient("mongodb://localhost:27018", directConnection=True)

# Seleciona o banco
db = client["monitoramento_urbano"]

# Seleciona a eventos
eventos = db["eventos"]

#adicionado para tentar criar o index geoespacial
eventos.create_index([("localizacao", "2dsphere")])
print("Conexão realizada com sucesso!")