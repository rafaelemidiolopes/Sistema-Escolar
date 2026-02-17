# Sistema Escolar - CRUD em Python com MySQL

Sistema de gerenciamento escolar desenvolvido em Python, com persistência em banco de dados MySQL.

O projeto permite cadastro, atualização, listagem e exclusão de alunos e cursos, além de gerenciamento de matrículas.

---

## Funcionalidades

### 👤 Pessoas
- Cadastrar aluno
- Atualizar dados
- Deletar aluno
- Listar alunos cadastrados
- Listar alunos matriculados
- Listar alunos não matriculados

### 📚 Cursos
- Cadastrar curso
- Atualizar curso
- Listar cursos

### 📝 Matrículas
- Matricular aluno em curso
- Cancelar matrícula
- Listar alunos por curso
- Contar alunos por curso

---

## Tecnologias Utilizadas

- Python 3
- MySQL
- python-dotenv
- mysql-connector-python

---

## Estrutura do Projeto

├── main.py
├── database.py
├── pessoas.py
├── cursos.py
├── matriculas.py
├── utils.py
├── requirements.txt
├── .gitignore
└── .env (não versionado)

---

## Configuração

1. Instale as dependências:

---

2. Crie um arquivo `.env` na raiz do projeto com:
BD_HOST=localhost
BD_USER=seu_usuario
BD_PASSWORD=sua_senha
BD_NAME=Sistema_Escolar

⚠️ O arquivo `.env` não deve ser enviado ao GitHub.

---

## Execução

O sistema cria automaticamente o banco de dados e as tabelas caso não existam.

---

## Modelagem do Banco

O sistema possui três tabelas principais:

- pessoas
- cursos
- matriculas (relacionamento entre pessoas e cursos)

Relacionamento:
- Uma pessoa pode estar matriculada em vários cursos.
- Um curso pode ter vários alunos.

---

## Boas Práticas Aplicadas

- Uso de variáveis de ambiente para credenciais
- Separação de responsabilidades em módulos
- Queries parametrizadas para evitar SQL Injection
- Validação de dados no terminal
- Organização de código em camadas