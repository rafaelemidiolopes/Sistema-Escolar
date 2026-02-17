def matricular_pessoa_no_curso(id_aluno, id_curso, cursor):
    cursor.execute('insert into matriculas (idPessoa, idCurso) values (%s, %s)', (id_aluno, id_curso))
    
def pessoa_esta_matriculada(cursor, id_aluno):
    cursor.execute('select 1 from matriculas where idPessoa = %s;', (id_aluno,))
    return cursor.fetchone() is not None

def pessoa_esta_matriculada_no_curso(cursor, id_aluno, id_curso):
    sql = 'select 1 from matriculas where idPessoa = %s and idCurso = %s'
    cursor.execute(sql, (id_aluno, id_curso)) 
    return cursor.fetchone() is not None

def cancelar_matricula_no_curso(cursor, id_aluno, id_curso):
    cursor.execute('delete from matriculas where idPessoa = %s and idCurso = %s; ', (id_aluno, id_curso))
    
def cancelar_matricula_do_aluno_em_todos_cursos(cursor, id_aluno):
    cursor.execute('delete from matriculas where idPessoa = %s',(id_aluno,))
    
def tem_pessoa_matriculado_no_curso(cursor, id_curso):
    cursor.execute('select 1 from matriculas M join cursos C on M.idCurso = C.id where M.idCurso = %s group by C.id having count(*) > 0', (id_curso,))
    return cursor.fetchone() is not None

def tem_pessoa_matriculada(cursor):
    cursor.execute('select count(id) from matriculas;')
    quant_ids = cursor.fetchone()
    return False if quant_ids[0] == 0 else True

def quantas_alunos_matriculados_no_curso(cursor, id_curso):
    cursor.execute('select count(*) from pessoas P join matriculas M on M.idPessoa = P.id join cursos C on C.id = M.idCurso where M.idCurso = %s', (id_curso,))
    return cursor.fetchone()

def mostrar_cursos_com_pessoas_matriculadas(cursor):
    cursor.execute('select * from cursos C join matriculas M on C.id = M.idCurso;')
    cursos_com_matriculas = cursor.fetchall()
    print(f"{'id':<4} {'Nome':<10} {'mensalidade':>21} {'carga horária':>20}")
    for curso in cursos_com_matriculas:
        print(f'{curso[0]:<4}', end=' ')
        print(f'{curso[1]:<10}', end=' ')
        print(f'{curso[2]:>15}', end=' ')
        print(f'{curso[3]:>15}')
        
def mostrar_pessoas_matriculadas(cursor):
    cursor.execute('select P.id, P.nome, P.idade, P.email, P.whatsapp, C.id, C.nome from pessoas P left join matriculas M on M.idPessoa = P.id left join cursos C on C.id = M.idCurso where M.id is not null;')
    alunos = cursor.fetchall()
    print(f"{'Id Aluno':<10} {'Nome aluno':<30} {'Idade':<10} {'Email':<30} {'Whatsapp':<14}  |  {'Id Curso':>13} {'Nome Curso':>21}")
    for aluno in alunos:
        print(f'{aluno[0]:<10}', end=' ')
        print(f'{aluno[1][:30]:<30}', end=' ')
        print(f'{aluno[2]:<10}', end=' ')
        print(f'{aluno[3][:30]:<30}', end=' ')
        print(f'{aluno[4]:<8}', end=' ')
        print(f'{aluno[5]:>15}', end=' ')
        print(f'{aluno[6][:30]:>23}')