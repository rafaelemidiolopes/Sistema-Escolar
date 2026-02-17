letra_vermelha = '\033[31m'
letra_normal = '\033[m'
letra_verde = '\033[32m'
import pessoas, database, cursos, utils, matriculas
if database.banco_de_dados_existe() == False:
    database.criar_banco_de_dados()
    conexao = database.conectar_banco_de_dados()
    cursor = conexao.cursor()
    database.criar_tabelas(cursor)
    database.salvar_banco_de_dados(conexao)
else:
    conexao = database.conectar_banco_de_dados()
    cursor = conexao.cursor()
opcao = 0
while opcao != 14:
    while True:
        utils.mostrar_menu_principal()
        opcao = utils.validar_opcao()
        if not utils.opcao_existe(opcao):
            utils.confirmacao_para_tentar_novamente()
            continue
        break
    
    if opcao == 1:
        nome = utils.validar_nome('Digite o nome do aluno: ') 
        while True:    
            print('')
            idade = utils.validar_numero_inteiro('Digite a idade da pessoa (entre 15 e 80 anos) usando apenas números inteiros: ')    
            if not utils.idade_eh_permitida(idade):
                print(f'{letra_vermelha}Erro. Você digitou uma idade inválida. {letra_normal}')
                utils.confirmacao_para_tentar_novamente()
                continue
            break
        while True:                   
            print('')
            email = input('Digite o email do aluno (exemplo123@gmail.com): ')
            if not utils.validar_email(email):
                print(f'{letra_vermelha}Erro. Você digitou um email inválido! {letra_normal}')
                utils.confirmacao_para_tentar_novamente()
                continue
            emails_existentes = utils.buscar_emails(cursor)
            if utils.email_existe(emails_existentes, email):
                print(f'{letra_vermelha}Erro. Você digitou um email já que já foi cadastrado por outro aluno. {letra_normal}')
                utils.confirmacao_para_tentar_novamente()
                continue
            break
        while True:
            print('')
            whatsapp = utils.validar_whatsapp('Digite o número de whatsapp da pessoa utilizando apenas números inteiros e neste formato sem ddd -> xxxxx xxxx:  ')
            if not utils.whatsapp_tem_9_numeros(whatsapp):
                print(f'{letra_vermelha}Erro. Você digitou um formato de número de Whatsapp inválido.{letra_normal}')
                utils.confirmacao_para_tentar_novamente()
                continue
            whatsapps_existentes = utils.buscar_whatsapps(cursor)
            if utils.whatsapp_existe(whatsapp, whatsapps_existentes):
                print(f'{letra_vermelha}Erro. o número de Whatsapp digitado já foi cadastrado por outro aluno. {letra_normal}')
                utils.confirmacao_para_tentar_novamente()
                continue
            break
        dados_pessoa = [nome, idade, email, str(whatsapp)]
        pessoas.cadastrar_pessoa(dados_pessoa, cursor)
        database.salvar_banco_de_dados(conexao)
        print(f'{letra_verde}Pessoa cadastrada com sucesso.{letra_normal} ')
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
        
    if opcao == 2:
        if not pessoas.tem_pessoa_cadastrada(cursor):
            print(f'{letra_vermelha}Erro. Ainda não há pessoas cadastradas, você precisa cadastrar alguém antes de listar pessoas{letra_normal}')
        else:
            print('')
            pessoas.mostrar_pessoas_n_matriculadas(cursor)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
    
    if opcao == 3:
        if not matriculas.tem_pessoa_matriculada(cursor):
            print(f'{letra_vermelha}Erro. Ainda não há alunos matriculados. Você precisa matricular alguém antes de listar os alunos matriculados.{letra_normal}')
        else:
            print('')
            matriculas.mostrar_pessoas_matriculadas(cursor)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
            
    if opcao == 4:
        if not pessoas.tem_pessoa_cadastrada(cursor):
            print(f'{letra_vermelha}Erro. Não é possivel listar pessoas pois não há pessoas cadastradas no sistema. {letra_normal}')
        else:
            print('')
            pessoas.mostrar_todas_pessoas(cursor)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
           
    if opcao == 5:
        if not pessoas.tem_pessoa_cadastrada(cursor):
            print(f'{letra_vermelha}Erro. Ainda não há pessoas cadastradas. Você precisa cadastrar alguém antes de deletar uma pessoa. {letra_normal} ')
        elif not pessoas.tem_pessoa_n_matriculada(cursor):
            print(f'{letra_vermelha}Erro. O sistema não possui pessoas matriculadas!')
        else:    
            print('')     
            pessoas.mostrar_todas_pessoas(cursor)
            while True:
                print('')
                id_pessoa = utils.validar_numero_inteiro('Digite o Id da pessoa que você deseja deletar (o id de cada aluno está localizado na primeira coluna da lista) usando apenas números inteiros: ')
                if not pessoas.tem_pessoa_no_id(cursor, id_pessoa):
                    print(f'{letra_vermelha}Erro. Você digitou um número de id que não possui uma pessoa cadastrada. {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                break
            campos = ['Nome', 'Idade', 'Email', 'Whatsapp']
            print('')
            utils.mostrar_campos(campos)
            campo_escolhido = utils.validar_campo(campos)         
            print(f'Campo escolhido: {campo_escolhido}')
            print('')
            if campo_escolhido == 'Nome':
                print('')
                novo_dado_pessoa = utils.validar_nome('Digite o novo nome da pessoa: ')
            elif campo_escolhido == 'Idade':
                while True:
                    print('')
                    novo_dado_pessoa = utils.validar_idade('Digite a nova idade da pessoa usando apenas números inteiros: ')
                    if not utils.idade_eh_permitida(novo_dado_pessoa):
                        print(f'{letra_vermelha}Erro. Você digitou uma idade inválida. {letra_normal}')
                        utils.confirmacao_para_tentar_novamente()
                        continue
                    break
            elif campo_escolhido == 'Email':
                while True:
                    print('')
                    email = input('Digite o email da pessoa neste formato -> (exemplo123@gmail.com): ')
                    if not utils.validar_email(email):
                        print(f'{letra_vermelha}Erro. Você digitou um email inválido! {letra_normal}')
                        utils.confirmacao_para_tentar_novamente()
                        continue  
                    emails_existentes = utils.buscar_emails(cursor)
                    if utils.email_existe(emails_existentes):
                        print(f'{letra_vermelha}Erro. O email digitado já foi cadastrado por outro aluno.  {letra_normal}')
                        utils.confirmacao_para_tentar_novamente()
                        continue
                    break
            else:
                while True:
                    print('')
                    novo_dado_pessoa = utils.validar_whatsapp('Digite o novo número de whatsapp do aluno sem ddd (xxxxx xxxx): ')
                    if not utils.whatsapp_tem_9_numeros(novo_dado_pessoa):
                        print(f'{letra_vermelha}Erro. Você digitou um formato de número de Whatsapp inválido.{letra_normal}')
                        utils.confirmacao_para_tentar_novamente()
                        continue
                    whatsapps_existentes = pessoas.buscar_whatsapps(cursor)
                    if utils.whatsapp_existe(novo_dado_pessoa, whatsapps_existentes):
                        print(f'{letra_vermelha}Erro. Você digitou um número de whatsapp já cadastrado por outro aluno.{letra_normal}')
                        utils.confirmacao_para_tentar_novamente()
                        continue
                    break
                pessoas.alterar_dados_pessoa(novo_dado_pessoa, id_pessoa, campo_escolhido, cursor)
                print(f'{letra_verde}Dado do aluno atualizado com sucesso.{letra_normal}')
                database.salvar_banco_de_dados(conexao)
                break
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
        
    if opcao == 6:
        if not pessoas.tem_pessoa_cadastrada(cursor):
            print(f'{letra_vermelha}Erro. Não é possivel deletar alunos dos sistema pois não há alunos cadastrados. {letra_normal} ')
        else:
            print('')
            pessoas.mostrar_todas_pessoas(cursor)
            while True:
                id_pessoa = utils.validar_numero_inteiro('Digite o Id do aluno (localizado na primeira coluna da tabela) utilizando apenas números inteiros: ')
                if not pessoas.tem_pessoa_no_id(cursor, id_pessoa):
                    print(f'{letra_vermelha}Erro. Você digitou um Id que não possui uma pessoa cadastrada. {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                break
            if matriculas.pessoa_esta_matriculada(cursor, id_pessoa):
                matriculas.cancelar_matricula_do_aluno_em_todos_cursos(cursor, id_pessoa)
            pessoas.deletar_pessoa(cursor, id_pessoa)
            print(f'{letra_verde}Aluno deletado do sistema com sucesso! {letra_normal}')
            database.salvar_banco_de_dados(conexao)
        utils.confirmacao_para_voltar_ao_menu_principal() 
        utils.limpar_tela()       
        
    if opcao == 7:
        nome_curso = utils.validar_nome('Digite o nome do curso utilizando apenas letras: ')
        print('')
        mensalidade = cursos.validar_mensalidade('Digite o valor da mensalidade: ')
        print('')
        carga_horaria = utils.validar_numero_inteiro('Digite a quantidade de horas de carga horária utilizando apenas números inteiros: ')
        dados = [nome_curso, mensalidade, carga_horaria]
        cursos.cadastrar_curso(dados, cursor)
        print(f'{letra_verde}Curso cadastrado com sucesso. {letra_normal}')
        database.salvar_banco_de_dados(conexao)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
        
    if opcao == 8:
        if not cursos.tem_curso_cadastrado(cursor):
            print(f'{letra_vermelha}Erro. Não é possivel listar os cursos pois ainda não existe cursos cadastrados! {letra_normal}')
        else:
            print('')
            cursos.mostrar_todos_cursos(cursor)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
            
    if opcao == 9:
        if not cursos.tem_curso_cadastrado(cursor):
            print(f'{letra_vermelha}Erro. Não é possivel atualizar os dados de um curso pois não há cursos cadastrados! {letra_normal}')
        else:
            print('')
            cursos.mostrar_todos_cursos(cursor)
            while True:
                id_curso = utils.validar_numero_inteiro('Digite o Id do curso, ele está localizado na primeira coluna da linha do curso que você deseja atualizar: ')
                if not cursos.curso_existe(cursor, id_curso):
                    print(f'{letra_vermelha}Erro. O Id digitado não possui um curso. {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    utils.limpar_tela()
                    continue
                break
            campos = ['Nome', 'Mensalidade', 'Carga horária']
            print('')
            utils.mostrar_campos(campos)
            campo_escolhido = utils.validar_campo(campos)
            if campo_escolhido == 'Nome':
                novo_dado = utils.validar_nome('Digite o novo nome do curso: ')   
            elif campo_escolhido == 'Mensalidade':
                novo_dado = cursos.validar_mensalidade('Digite o novo valor da mensalidade: ')            
                campo_escolhido = 'valor_mensalidade'                   
            else:
                campo_escolhido = 'carga_horaria'
                novo_dado = utils.validar_numero_inteiro('Digite a nova carga horária do curso>')
            cursos.atualizar_dado_curso(cursor, campo_escolhido, novo_dado, id_curso)
            print(f'{letra_verde}Campo atualizado! {letra_normal}')
            database.salvar_banco_de_dados(conexao)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
            
    if opcao == 10:
        if not pessoas.tem_pessoa_cadastrada(cursor):
            print(f'{letra_vermelha}Não é possivel matricular um aluno, pois ainda não há alunos cadastrados no sistema1  {letra_normal}')
        elif not cursos.tem_curso_cadastrado(cursor):
            print(f'{letra_vermelha}Não é possivel matricular um aluno, pois ainda não há cursos cadastrados no sistema! {letra_normal}')
        else:
            while True:
                print('')
                pessoas.mostrar_todas_pessoas(cursor)
                id_aluno = utils.validar_numero_inteiro('Digite o número de Id do aluno que você deseja cadastrar (o Id está localizado na primeira coluna): ')
                if not pessoas.tem_pessoa_no_id(cursor, id_aluno):
                    print(f'{letra_vermelha}Erro. Você digitou um número de id que não possui uma pessoa cadastrada! {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                break
            while True: 
                print('')
                cursos.mostrar_todos_cursos(cursor)
                id_curso = utils.validar_numero_inteiro('Digite o número de id do curso que o aluno será matriculado (o id do curso está localizado na primeira coluna): ')
                if not cursos.curso_existe(cursor, id_curso):
                    print(f'{letra_vermelha}Erro. Você digitou um número de id que não possui um curso cadastrado!{letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                if matriculas.pessoa_esta_matriculada_no_curso(cursor, id_aluno, id_curso):
                    print('Erro. O aluno já está matriculado nesse curso! ')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                break
            matriculas.matricular_pessoa_no_curso(id_aluno, id_curso, cursor)
            print(f'{letra_verde}Aluno matriculado com sucesso! {letra_normal}')
            database.salvar_banco_de_dados(conexao)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
                
    if opcao == 11:
        if not cursos.tem_curso_cadastrado(cursor):
            print(f'{letra_vermelha}Erro. não é possivel cancelar a matricula de um aluno pois não há cursos cadastrados.{letra_normal}')
        elif not pessoas.tem_pessoa_cadastrada(cursor):
            print(f'{letra_vermelha}Erro. não é possivel cancelar a matricula de um aluno pois não há pessoas cadastradas.{letra_normal}')  
        elif not matriculas.tem_pessoa_matriculada(cursor):
            print(f'{letra_vermelha}Erro. não é possivel cancelar a matricula de um aluno pois não há alunos matriculados.{letra_normal}')                
        else:
            print('')
            matriculas.mostrar_pessoas_matriculadas(cursor)
            utils.confirmacao_para_continuar()
            while True:
                id_aluno = utils.validar_numero_inteiro('Digite o número de Id da pessoa (o Id está localizado na primeira coluna): ')
                if not matriculas.tem_pessoa_matriculada_no_id(cursor, id_aluno):
                    print(f'{letra_vermelha}Erro. Você digitou um Id que não possui aluno cadastrado. {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                break
            while True:
                print('')
                id_curso = utils.validar_numero_inteiro('Digite o Id do curso que o aluno que você deseja cancelar a matricula está matriculado (o Id curso está na coluna "Id Curso"):')
                if not cursos.curso_existe(cursor, id_curso):
                    print(f'{letra_vermelha}Erro. Você digitou um número de id que não possui um curso cadastrado.  {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    utils.limpar_tela()
                    continue
                if not matriculas.pessoa_esta_matriculada_no_curso(cursor, id_aluno, id_curso):
                    print(f'{letra_vermelha}Erro. O aluno que você escolheu não está matriculado nesse curso!  {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    utils.limpar_tela()
                    continue
                break
            matriculas.cancelar_matricula_no_curso(cursor, id_aluno, id_curso)
            print(f'{letra_verde}Matricula cancelada com sucesso.{letra_normal}')
            database.salvar_banco_de_dados(conexao)
            break
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
                
    if opcao == 12:
        if not matriculas.tem_pessoa_matriculada(cursor):
            print(f'{letra_vermelha}Erro. Não é possivel prosseguir pois não há alunos matriculados.{letra_normal}')
        else:
            while True:
                print('')
                matriculas.mostrar_cursos_com_pessoas_matriculadas(cursor)
                id_curso = utils.validar_numero_inteiro('Digite o número de id do curso que você deseja ver os alunos que estão matriculados(o id está na primeira coluna): ')          
                if not cursos.curso_existe(cursor, id_curso):
                    print(f'{letra_vermelha}Erro. O id do curso digitado não existe.{letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                if cursos.curso_existe(cursor, id_curso) == True and matriculas.tem_pessoa_matriculado_no_curso(cursor, id_curso) == False:
                    print(f'{letra_vermelha}Erro. O curso está cadastrado no sistema, porém não possui alunos matriculados!{letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                break
            print('')
            cursos.mostrar_alunos_do_curso(cursor, id_curso)
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
        
    if opcao == 13:
        if not cursos.tem_curso_cadastrado(cursor):
            print(f'{letra_vermelha}Erro. Ainda não há cursos cadastrados no sistema!{letra_normal}')
        elif not matriculas.tem_pessoa_matriculada(cursor):
            print(f'{letra_vermelha}Erro. Ainda não há alunos matriculados. {letra_normal}')
        else:
            while True:
                print('')
                matriculas.mostrar_cursos_com_pessoas_matriculadas(cursor)
                id_curso = utils.validar_numero_inteiro('Digite o número de id do curso que você deseja ver quantos alunos possui(o id está localizado na primeira coluna): ')
                if not cursos.curso_existe(cursor, id_curso):
                    print(f'{letra_vermelha}Erro. O id digitado não possui um curso cadastrado. {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                if matriculas.tem_pessoa_matriculado_no_curso(cursor, id_curso) == False and cursos.curso_existe(cursor, id_curso) == True:
                    print(f'{letra_vermelha}Erro. O curso digitado está cadastrado no sistema, porém não possui alunos matriculados! {letra_normal}')
                    utils.confirmacao_para_tentar_novamente()
                    continue
                else:
                    print('')
                    quant_alunos_curso = matriculas.quantos_alunos_matriculados_no_curso(cursor, id_curso)
                    print(f'O curso possui {quant_alunos_curso[0]} alunos matriculados! ')
                    break
        utils.confirmacao_para_voltar_ao_menu_principal()
        utils.limpar_tela()
print('Sistema encerrado! ')
database.fechar_banco_de_dados(cursor, conexao)