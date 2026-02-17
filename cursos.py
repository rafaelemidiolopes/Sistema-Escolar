import database, utils
letra_vermelha = '\033[31m'
letra_normal = '\033[m'
def tem_curso_cadastrado(cursor):
    cursor.execute('select count(*) from cursos;')
    quant_cursos = cursor.fetchone()
    return False if quant_cursos[0] == 0 else True

def mostrar_todos_cursos(cursor):
    cursor.execute('select * from cursos; ')
    dados = cursor.fetchall()
    print(f"{'id':<4} {'Nome':<10} {'mensalidade':>21} {'carga horária':>20}")
    for dado in dados:
        print(f'{dado[0]:<4}', end=' ')
        print(f'{dado[1]:<10}', end=' ')
        print(f'{dado[2]:>15}', end=' ')
        print(f'{dado[3]:>15}')

def cadastrar_curso(dados, cursor):
    cursor.execute('insert into cursos (nome, valor_mensalidade, carga_horaria) values (%s, %s, %s)', dados)

def validar_mensalidade(txt):
    while True:
        try:
            return float(input(txt).replace(',', '.'))
        except ValueError:
            print('\033[31m Erro. você digitou algum caractére inválido. Digite apenas números \033[m')
            utils.confirmacao_para_tentar_novamente()
            continue
        except Exception as e:
            utils.confirmacao_apos_erro_inesperado(e)
            return exit()
        
def curso_existe(cursor, id_curso):
    cursor.execute('select 1 from cursos where id = %s; ', (id_curso,))
    return cursor.fetchone() is not None

def atualizar_dado_curso(cursor, campo, novo_dado, id_curso):
    sql = f"update cursos set {campo} = %s where id = %s"
    cursor.execute(sql, (novo_dado, id_curso))
        
def mostrar_alunos_do_curso(cursor, id_curso):
    cursor.execute('select P.id, P.nome, P.idade, P.email, P.whatsapp, C.id, C.nome from pessoas P join matriculas M on M.idPessoa = P.id left join cursos C on C.id = M.idCurso where M.idcurso = %s;', (id_curso,))
    alunos_do_curso = cursor.fetchall()
    print(f"{'Id Aluno':<10} {'Nome aluno':<30} {'Idade':<10} {'Email':<30} {'Whatsapp':<14}  |  {'Id Curso':>13} {'Nome Curso':>21}")
    for aluno in alunos_do_curso:
        print(f'{aluno[0]:<10}', end=' ')
        print(f'{aluno[1][:30]:<30}', end=' ')
        print(f'{aluno[2]:<10}', end=' ')
        print(f'{aluno[3][:30]:<30}', end=' ')
        print(f'{aluno[4]:<8}', end=' ')
        print(f'{aluno[5]:>15}', end=' ')
        print(f'{aluno[6][:30]:>23}')