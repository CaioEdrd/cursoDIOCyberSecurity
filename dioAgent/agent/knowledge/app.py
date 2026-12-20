import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    cursor = conexao.cursor()
    #problema encontrado pelo Hermes
    # query = f"SELECT * FROM usuarios WHERE surename = '{usuario}' AND password = '{senha}'"

    # cursor.execute(query)
    #problema corrigido pelo Hermes
    query = f"SELECT * FROM usuarios WHERE surename = ? AND password = ?"

    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso permitido!"
    else:
        return "Acesso Negado!"


#Comando para o Hermes:
#Atue como um Especialista AppSec. Leia o arquivo app.py dentro da pasta agent>knowledge. Identifique se existe alguma falha crítica, explique como um atacante pode explora-la,
#cite a técnica correspondente no MITRE ATT&CK e me passe o trecho a ser corrigido com o código correto.