lista_aluno = [
  {"id": 1, "nome": "Ana Alicia",
   "telefone": "(86) 99571-6131", "cidade": "Demerval Lobao"},
   {"id": 2, "nome": "Murilo Rangel",
   "telefone": "(86) 99571-6132", "cidade": "Corrente"},
   {"id": 3, "nome": "Maria Rita",
   "telefone": "(86) 99571-6133", "cidade": "Timon"},
]
   
   
def listar():
    return lista_aluno

def cadastrar(nome, telefone, cidade):
    # Sem banco de dados: o novo id é o id do último aluno + 1
    if len(lista_aluno) == 0:
        novo_id = 1
    else:
        ultimo = lista_aluno[-1]
        novo_id = ultimo["id"] + 1


    aluno = {"id": novo_id, "nome": nome,
             "telefone": telefone, "cidade": cidade}
    lista_aluno.append(aluno)
    return aluno
