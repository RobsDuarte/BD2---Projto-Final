
def print_event(evento):
    print("----------------------------")
    print("ID:", evento["idEvento"])
    print("Tipo:", evento["tipo"])
    print("Descrição:", evento["descricao"])
    print("Data e Hora:", evento["dataHora"])
    print("Gravidade:", evento["gravidade"])  
    print("Status:", evento["status"])  
    print("Bairro:", evento["bairro"])
    print("Cidade:", evento["cidade"])
    print("Localização:", evento["localizacao"])
    print("Reportante:", evento["reportante"])