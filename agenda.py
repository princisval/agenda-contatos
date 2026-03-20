def criar_contato(agenda, nome, telefone, email):
    contato = {"nome": nome, "telefone": telefone, "email": email, "favorito": False }
    agenda.append(contato)
    print(f'\nContato "{nome}" foi criado com sucesso')
    return

def listar_contato(agenda):
    if not agenda:
        print("\nNão há contato salvo na lista!")
        return
    print("\n-------- Contatos --------")
    if agenda:
        for indice, contato in enumerate(agenda, start=1):        
            status = "[*]" if contato["favorito"] else "[ ]"        
            nome = contato["nome"]
            telefone = contato["telefone"]
            email = contato["email"]
            print(f"{status}[{indice}] {nome} - {telefone} - {email}")
    else:
        print("\nNão há contato salvo na lista!")
    return

def editar_nome(agenda, indice_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):
        nome_atualizado = input("Digite o novo nome do contato: ")
        agenda[indice_contato_ajustado]["nome"] = nome_atualizado
        print(f"Nome do contato {indice_contato} atualizado para: {nome_atualizado}")
    else:
        print("\nNúmero do contato inválido!")
    return   

def editar_telefone(agenda, indice_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):
        telefone_atualizado = input("Digite o novo telefone do contato: ")
        agenda[indice_contato_ajustado]["telefone"] = telefone_atualizado
        print(f"Telefone do contato {indice_contato} atualizado para: {telefone_atualizado}")
    else:
        print("\nNúmero do contato inválido!")
    return   

def editar_email(agenda, indice_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):
        email_atualizado = input("Digite o email do contato: ")
        agenda[indice_contato_ajustado]["email"] = email_atualizado
        print(f"Email do contato {indice_contato} atualizado para: {email_atualizado}")
    else:
        print("\nNúmero do contato inválido!")
    return 

def editar_tudo(agenda, indice_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):
        nome_atualizado = input("Digite o novo nome do contato: ")
        telefone_atualizado = input("Digite o novo telefone do contato: ")
        email_atualizado = input("Digite o novo email do contato: ")
        agenda[indice_contato_ajustado]["nome"] = nome_atualizado
        agenda[indice_contato_ajustado]["telefone"] = telefone_atualizado
        agenda[indice_contato_ajustado]["email"] = email_atualizado
        print(f"Contato atualizado para: {nome_atualizado} - {telefone_atualizado}- {email_atualizado}")
    else:
        print("\nNúmero do contato inválido!")
    return  

def favoritar_usuario (agenda, indice_contato):    
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):
        agenda[indice_contato_ajustado]["favorito"] = True
        print(f"Contato {indice_contato} marcado como Favorito: ")
    else:
        print("Número do contato inválido!")
    return

def desfavoritar_usuario (agenda, indice_contato):    
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):
        agenda[indice_contato_ajustado]["favorito"] = False
        print(f"Contato {indice_contato} desmarcado como Favorito: ")
    else:
        print("Número do contato inválido!")
    return

def listar_contato_favorito(agenda):
    print("\n-------- Favoritos --------")
    if not agenda:
        print("\nNão há contato salvo na lista!")
        return
    encontrou = False
    for indice, contato in enumerate(agenda, start=1):
        if contato["favorito"]:
            status = "[*]"
            nome = contato["nome"]
            telefone = contato["telefone"]
            email = contato["email"]
            print(f"{status}[{indice}] {nome} - {telefone} - {email}")
            encontrou = True
    if not encontrou:
        print("\nNão há favoritos na lista!")
    return


def deletar_contato(agenda):
    if agenda:
        indice_usuario = input("Digite o número do contato a ser deletado: ")
        indice_ajustado = int(indice_usuario) - 1
        if indice_ajustado >= 0 and indice_ajustado < len(agenda):
            agenda.pop(indice_ajustado)
            print(f"Contato [{indice_usuario}] deletado!")
        else:
            print("Número do contato inválido!")    
    return


agenda =  []

while True:
    print("-------- Agenda de Contatos --------\n")

    print("[1] Criar contato")
    print("[2] Listar contato")
    print("[3] Editar contato")
    print("[4] Favoritos")
    print("[5] Favoritar um contato")
    print("[6] Desfavoritar um contato")
    print("[7] Deletar contato")
    print("[0] Encerrar Programa")

    opcao = input("\nDigite a opção desejada: ")

    if opcao == "1":
        nome = input("\nDigite um nome: ")
        telefone = input("Digite o número de telefone: ")
        email = input("Digite o email: ")
        criar_contato(agenda, nome, telefone, email)

    elif opcao == "2":
        listar_contato(agenda)

    elif opcao == "3":
        listar_contato(agenda)
        indice_contato = input("\nDigite o número do contato a ser editado: ")  
        indice_contato_ajustado = int(indice_contato) - 1
        if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(agenda):    
            opcao_edicao = input("O que você deseja alterar?\n[1] Nome\n[2] Telefone\n[3] Email\n[4] Tudo\n")
            if opcao_edicao == "1":
                editar_nome(agenda, indice_contato)
            elif opcao_edicao == "2":
                editar_telefone(agenda, indice_contato)
            elif opcao_edicaoo == "3":
                editar_email(agenda, indice_contato)
            elif opcao_edicao == "4":
                editar_tudo(agenda, indice_contato)

            else:
                print("Opção inválida")
        else:
            print("Número do contato inválido!")

    elif opcao == "4":
        listar_contato_favorito(agenda)
    
    elif opcao =="5":        
        listar_contato(agenda)
        if agenda:
            indice_escolhido = input("\n Selecione o contato que deseja favoritar: ")
            favoritar_usuario(agenda, indice_escolhido)

    elif opcao =="6":
        listar_contato_favorito(agenda)
        if agenda:
            indice_escolhido = input("\n Selecione o contato que deseja desfavoritar: ")
            desfavoritar_usuario(agenda, indice_escolhido)

        
    elif opcao == "7":
        listar_contato(agenda)
        deletar_contato(agenda)

    elif opcao == "0":
        print("\nPrograma encerrado")
        break
    
    else:
        print("Opção inválida!")


    print("\n")