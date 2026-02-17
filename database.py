import mysql.connector, os
from dotenv import load_dotenv

load_dotenv()
def conectar_banco_de_dados():
    conexao = mysql.connector.connect(host=os.getenv("BD_HOST"),
    user=os.getenv("BD_USER"),
    password=os.getenv("BD_PASSWORD"),
    database=os.getenv("BD_NAME"))
    return conexao

def salvar_banco_de_dados(conexao):
    conexao.commit()
    
def fechar_banco_de_dados(conexao, cursor):
    cursor.close()
    conexao.close()
    
def banco_de_dados_existe():
    try:
        mysql.connector.connect(host=os.getenv("BD_HOST"),
    user=os.getenv("BD_USER"),
    password=os.getenv("BD_PASSWORD"),
    database=os.getenv("BD_NAME"))
        return True
    except:
        return False
    
def criar_banco_de_dados():
    conexao = mysql.connector.connect(host=os.getenv("BD_HOST"),
    user=os.getenv("BD_USER"),
    password=os.getenv("BD_PASSWORD"))
    cursor = conexao.cursor()
    cursor.execute('create database Sistema_Escolar;')
    
def criar_tabelas(cursor):    
    cursor.execute('Use Sistema_Escolar;')
    sql_pessoas = 'Create table pessoas(id int not null auto_increment, nome varchar(30) not null, idade int not null, email varchar(45) not null unique, whatsapp varchar(11) not null unique, primary key(id));'
    cursor.execute(sql_pessoas)
    sql_cursos = 'Create table cursos(id int not null auto_increment, nome varchar(30) not null, valor_mensalidade float not null, carga_horaria int not null, primary key(id));'
    cursor.execute(sql_cursos)
    sql_matriculas = 'Create table matriculas (id int not null auto_increment, idPessoa int, idCurso int, foreign key(idPessoa) references pessoas(id), foreign key (idCurso) references cursos(id), primary key(id))'
    cursor.execute(sql_matriculas)