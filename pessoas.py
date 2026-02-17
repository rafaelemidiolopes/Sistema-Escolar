import database, utils
letra_vermelha = '\033[31m'
letra_normal = '\033[m'
       
def tem_pessoa_cadastrada(cursor):
    cursor.execute('Select count(*) from pessoas; ')
    dados = cursor.fetchone()
    return False if dados[0] == 0 else True
    
def deletar_pessoa(cursor, id_aluno):
    cursor.execute("Delete from pessoas where id = '%s'", (id_aluno,))
    
def cadastrar_pessoa(dados, cursor):
    sql_cadastrar_aluno = 'insert into pessoas (nome, idade, email, whatsapp) values (%s, %s, %s, %s);'
    cursor.execute(sql_cadastrar_aluno, dados)
    
def alterar_dados_pessoa(novo_dado, id_aluno, campo_escolhido, cursor):
    sql = f'update pessoas set {campo_escolhido} = %s where Id = %s'
    cursor.execute(sql, (novo_dado, id_aluno))
    
def tem_pessoa_no_id(cursor, id_aluno):
    cursor.execute('select 1 from pessoas where idPessoa = %s;',(id_aluno,))
    return cursor.fetchone() is not None
    
def mostrar_pessoas_n_matriculadas(cursor):
    cursor.execute('Select * from pessoas P left join matriculas M on M.idPessoa = P.id left join cursos C on C.id = M.idCurso where M.id is null')
    dados_pessoas = cursor.fetchall()
    print(f"{'Id Aluno':<10} {'Nome aluno':<30} {'Idade':<10} {'Email':<30} {'Whatsapp':>12}")
    for dado in dados_pessoas:
        print(f'{dado[0]:<10}', end=' ')
        print(f'{dado[1][:30]:<30}', end=' ')
        print(f'{dado[2]:<10}', end=' ')
        print(f'{dado[3][:30]:<30}', end=' ')
        print(f'{dado[4]:>13}')
        
def mostrar_todas_pessoas(cursor):
    cursor.execute('select P.id, P.nome, P.idade, P.email, P.whatsapp, C.id, C.nome from pessoas P left join matriculas M on M.idPessoa = P.id left join cursos C on C.id = M.idCurso')
    dados = cursor.fetchall()
    print(f"{'Id Aluno':<10} {'Nome aluno':<30} {'Idade':<10} {'Email':<30} {'Whatsapp':>12}")
    for dado in dados:
        print(f'{dado[0]:<10}', end=' ')
        print(f'{dado[1][:30]:<30}', end=' ')
        print(f'{dado[2]:<10}', end=' ')
        print(f'{dado[3][:30]:<30}', end=' ')
        print(f'{dado[4]:>13}')        

def tem_pessoa_n_matriculada(cursor):
    cursor.execute('select count(*) from pessoas P left join matriculas M on M.idPessoa = P.id where M.idPessoa is null;')
    quantPessoas = cursor.fetchone()
    if quantPessoas[0] == 0:
        return False
    return True