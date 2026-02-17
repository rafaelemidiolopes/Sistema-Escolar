import utils, os
letra_vermelha = '\033[31m'
letra_normal = '\033[m'
def validar_numero_inteiro(txt):
    while True: 
        try:
            return int(input(txt))
        except (ValueError, TypeError):
            print(f'{letra_vermelha}Erro. Você digitou um número inválido. Use apenas números inteiros! {letra_normal}')
            confirmacao_para_tentar_novamente()
        except Exception as e:
            confirmacao_apos_confirmacao_apos_erro_inesperado(e)
            exit()
                    
def validar_nome(txt):
    while True:
        nome = input(txt)
        if nome == '':
            print(f'{letra_vermelha}Erro. É preciso escrever algum nome! {letra_normal}')
        elif not nome.replace(' ', '').isalpha():
            print(f'{letra_vermelha}Erro. Você digitou algum caractére inválido! {letra_normal}')
        else:
            return nome.capitalize()
        continue        
        
def confirmacao_para_voltar_ao_menu_principal():
    input('Por favor, digite qualquer tecla para voltar ao menu principal: ')

def confirmacao_para_tentar_novamente():
    input('Por favor, digite qualquer tecla e tente novamente: ')

def confirmacao_apos_confirmacao_apos_erro_inesperado(e):
    input(f'Opps... Ocorreu um erro inesperado. Erro: {e}. Por favor, digite qualquer tecla e inicie o programa novamente: ')
    
def confirmacao_para_continuar():
    input('Digite qualquer tecla para continuar: ')    
    
def mostrar_menu_principal():
    print('-='*30)
    print('Sistema Escolar'.center(30))
    print('=-'*30)
    print('\nOpção')
    print('1- Cadastrar pessoa no sistema')
    print('2- Listar pessoas não matriculadas')
    print('3- Listar alunos matriculados')
    print('4- Mostrar todas as pessoas')
    print('5- Atualizar dados de alunos')
    print('6- Deletar aluno do sistema')
    print('7- Cadastrar curso')
    print('8- listar cursos existentes')
    print('9- Atualizar dados de curso')
    print('10- Matricular aluno em curso ')
    print('11- Cancelar matricula de aluno')
    print('12- Listar alunos de um curso específico')
    print('13- Visualizar quantos alunos cada curso tem')
    print('14- Sair do sistema\n')
    
def validar_opcao():
    try:         
        return utils.validar_numero_inteiro('Digite o número que está à esquerda da opção que você deseja escolher: ')
    except ValueError:
        print(f'{letra_vermelha}Erro. Você não digitou um número inteiro! {letra_normal}')
        utils.confirmacao_para_tentar_novamente()
    except Exception as e:
            utils.confirmacao_apos_erro_inesperado(e)
            exit() 
        
def opcao_existe(opcao):
    if opcao < 1 or opcao > 14:
        print(f'{letra_vermelha}Erro. Você digitou uma opção inválida, use apenas números entre 1 e 14!  {letra_normal}')
        return False
    return True

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def validar_campo(campos_validos):
    while True:
        campo_escolhido = utils.validar_nome('Digite o nome do campo que você deseja atualizar: ')
        if campo_escolhido not in campos_validos:
            print(f'{letra_vermelha}Erro. Você digitou um campo inválido. {letra_normal}')
            utils.confirmacao_para_tentar_novamente()
            continue
        return campo_escolhido
    
def buscar_emails(cursor):
    cursor.execute('select email from pessoas; ')
    emails_existentes = cursor.fetchall()
    return emails_existentes

def buscar_whatsapps(cursor):
    cursor.execute('select whatsapp from pessoas;')
    whatsapps_existentes = cursor.fetchall()
    return whatsapps_existentes

def idade_eh_permitida(idade_aluno):
    return False if idade_aluno > 80 or idade_aluno < 15 else True

def whatsapp_tem_9_numeros(whatsapp):
    return True if len(str(whatsapp)) == 9 else False

def validar_email(email):
    if not email:
        return False
    if not '@' in email:
        return False   
    if email.count('@') != 1:
        return False   
    nomeEmail, dominio = email.split('@')
    if not nomeEmail or not dominio:
        return False   
    if not '.' in dominio or email.startswith('.') or email.endswith('.'):
        return False 
    return True 

def whatsapp_existe(whatsapp_pessoa, whatsapps_existentes):
    for numero in whatsapps_existentes:
        if whatsapp_pessoa == numero[0]:
            return True
    return False

def email_existe(emails_existentes, email):
    for email_atual in emails_existentes:
        if email in email_atual[0]:
            return True
    return False

def validar_whatsapp(txt):
    while True:
        whatsapp = input(txt).replace(' ','')
        try:
            return int(whatsapp)
        except ValueError:
            print(f'{letra_vermelha}Erro. Você digitou um formato de número de Whatsapp inválido.{letra_normal}')
            utils.confirmacao_para_tentar_novamente()
            continue
        except Exception as e:
            utils.confirmacao_apos_erro_inesperado(e)
            exit()
            
def mostrar_campos(campos):
    print('Os campos válidos são os seguintes: ')
    for campo in campos:
        print(campo)
    confirmacao_para_continuar()