'print("Gerenciador de Filmes") 
'''Enunciado
Crie um programa em Python que gerencie uma lista de filmes. O programa deve
permitir inserir títulos, organizar e manipular a lista usando apenas listas e strings.
 Ao final, versionar o código em um repositório no GitHub usando PyCharm ou terminal.

Passo a passo obrigatório
Peça ao usuário que digite os títulos dos filmes separados por vírgula.

Mostre:

Quantos filmes foram cadastrados - ------ cod: 2

O nome do primeiro filme da lista --------- cod: 3

O nome do último filme da lista ------- cog: 4

Peça ao usuário para adicionar mais um filme no final da lista. cod: 5

Peça ao usuário para adicionar um filme no início da lista. cod: 6

Peça ao usuário para remover um filme pelo nome. cod: 7

Mostre a lista de filmes em ordem alfabética. cod: 8

Inverta a ordem da lista e mostre o resultado. cod: 9

Faça uma cópia da lista original para a variável copia_filmes e limpe a original com clear. cod: 10

Mostre ambas as listas para o usuário. cod: 11

Crie um repositório no GitHub chamado gerenciador-de-filmes-simples. Inicialize com README e .gitignore de Python.

Clone o repositório para sua máquina.

Dentro da pasta clonada, crie o arquivo gerenciador_filmes.py e cole o código da solução.

Faça o primeiro commit com uma mensagem clara. Exemplo: feat: exercicio gerenciador de filmes simples.

Envie para o GitHub com push e confirme no site que o arquivo está na branch principal.'''



print("\nOlá! Seja bem-vindo ao Gerenciador de Filmes.\n")
cadastro_user=input("Digite seu nome: ")
digite_filmes=input("Digite os nomes dos filmes a serem adicionados utilizando vírgulas (exemplo: Filme X, Filme Y, Filme Z): ").strip()
filmes = digite_filmes
copia_filmes = []
if filmes != "":
    filmes = digite_filmes.split(",")
menu=input("\n___________________________________________\nMenu:\nDigite:\n 1 para Inserir Filmes em sua lista de filmes;\n 2 Para saber a quantidade de filmes estão cadastrados;\n 3 Para visualizar o nome do primeiro filme da lista;\n 4 Para visualizar o nome do último filme da lista;\n 5 Para adicionar um filme ao final da lista\n 6 Para adicionar um filme ao ínicio da lista;\n 7 Para excluir um filme da lista pelo nome;\n 8 Para ordenar os filmes em ordem alfabética;\n 9 Para inverter a ordem da lista\n 10 Para realizar uma cópia desta lista e limpar esta;\n 11 Para visualizar suas listas;\n 0 Para acessar o Menu;\n 00 Para encerrar o Gerenciador de Filmes\n Digite sua opção do Menu: ")
print("___________________________________________")
while menu!="00":
        if menu== "1":
            novo_filme=input("Digite o nome do filme a ser adicionado à lista ('Null' para voltar ao Menu): ")
            if novo_filme == "":
                print("Resposta vazia.")
            elif novo_filme.lower() == "null":
                pass
            else:
                filmes.append(novo_filme)
                print("Filme adicionado com sucesso!")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "2":
            print(f"A quantidade de filmes cadastrados é: {len(filmes)}")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "3":
            if len(filmes)> 0: #
                primeiro_filme = filmes[0]
                print(f"O primeiro filme da lista é: {primeiro_filme}")#
            else:
                print("Não há filmes cadastrados.")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "4":
            if len(filmes) > 0:
                ultimo_filme = filmes[-1] #Pesquisei e descobri que no Python -1 é o último elemento e assim suscetivamente (-2, -3 etc).
                print(f"O último filme da lista é: {ultimo_filme}")
            else:
                print("Não há filmes cadastrados.")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "5":
            adiciona_final=input("Digite o nome do filme a ser adicionado ao final da sua lista ('Null' para voltar ao menu): ")
            if adiciona_final.lower() in ["null", ""]:
                pass
            else:
                filmes.append(adiciona_final)
                print("Filme(s) adicionado(s) com sucesso!")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "6":
            adicionar_inicio_lista=input("Digite o nome de um filme a ser adicionado ao ínicio da lista ('Null' para voltar ao Menu): ")
            if adicionar_inicio_lista.lower() in ["null", ""]:
                pass
            else:
                filmes.insert(0, adicionar_inicio_lista)
                print("Filme adicionado ao início com sucesso!")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "7":
            remover_por_nome = input("Digite o nome de um filme a ser removido da sua lista ('Null' para voltar ao Menu): ").strip()
            if remover_por_nome.lower() in ["null", ""]:
                pass
            else:
                for f in filmes:
                    if f.lower() == remover_por_nome.lower():
                        filmes.remove(f)
                        print(f"Filme '{f}' removido com sucesso!")
                        break
                else:
                    print("Não é possível remover este filme, pois ele não está na lista.")
            menu = input("Digite sua opção do Menu: ")

        elif menu == "8":
            filmes.sort()
            print(f"A lista de filmes em ordem alfábética é {filmes}")
            menu = input("Digite sua opção do Menu: ") #aqui fiquei confuso se devo apenas mostrar em ordem ou realmente
            #alterar. Alterei permanentemente para o menur funcionar conforme minha configuração, mas poderia apenas usar
            #sorted, se for o caso.

        elif menu == "9":
            filmes.reverse() #
            print(f"A lista de filmes invertida é: {filmes}")
            menu = input("Digite sua opção do Menu: ")
        elif menu == "10":
            copia_filmes = filmes.copy()
            filmes.clear()
            print("Feito!")
            menu = input("Digite sua opção do Menu: ")
        elif menu == "11":
            print(f"A primeira lista de filmes é: {filmes} e a segunda lista de filmes é: {copia_filmes}")
            menu = input("Digite sua opção do Menu: ")
        elif menu == "0":
            print("\n___________________________________________\nMenu:\n 1 para Inserir Filmes em sua lista de filmes;\n 2 Para saber a quantidade de filmes estão cadastrados;\n 3 Para visualizar o nome do primeiro filme da lista;\n 4 Para visualizar o nome do último filme da lista;\n 5 Para adicionar um filme ao final da lista\n 6 Para adicionar um filme ao ínicio da lista;\n 7 Para excluir um filme da lista pelo nome;\n 8 Para ordenar os filmes em ordem alfabética;\n 9 Para inverter a ordem da lista\n 10 Para realizar uma cópia desta lista e limpar esta;\n 11 Para visualizar suas listas;\n 0 Para acessar o Menu;\n 00 Para encerrar o Gerenciador de Filmes\n")
            print("___________________________________________")
            menu = input("Digite sua opção do Menu: ")
        else:
            print("Opção inválida.")
            menu = input("Digite sua opção do Menu: ")
print(f"Encerrando. Até logo, {cadastro_user}. Sentiremos sua falta!")

