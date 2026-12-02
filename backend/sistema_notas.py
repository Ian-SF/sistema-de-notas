alunos = []
medias = []
situacoes = []


#menu principal
while True:
    print("\n===== SISTEMA DE NOTAS ANIME =====")
    print("1 - Cadastrar alunos")
    print("2 - Buscar aluno")
    print("3 - Editar aluno")
    print("4 - Remover aluno")
    print("5 - Mostrar relatório")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("===== CADASTRO DE ALUNOS =====")

        # cadastrar alunos
        for i in range(10):
            aluno = input(f"\nAluno {i + 1}: ")
            alunos.append(aluno)
            n1 = float(input(f"Digite uma nota: "))
            n2 = float(input(f"Digite uma segunda nota: "))
            media = (n1 + n2) / 2
            medias.append(media)

            if media < 7:
                print(f"{aluno}, sua média é {media}, ou seja, você está reprovado!")
                situacoes.append("Reprovado!")
            else:
                print(f"{aluno}, sua média é {media}, ou seja, você está aprovado!")
                situacoes.append("Aprovado!")

    elif opcao == "2":
        print("===== BUSCAR ALUNO =====")

        busca = input("Digite o nome do aluno que quer buscar: ")
        encontrado = False

        for i in range(len(alunos)):
            if alunos[i] == busca:
                encontrado = True
                print("Aluno encontrado!")
                print("Nome:", alunos[i])
                print("Média:", medias[i])
                print("Situacao:", situacoes[i])

        if encontrado == False:
            print("Aluno não encontrado!")

    elif opcao == "3":
        print("===== EDITAR ALUNO =====")
        busca = input("Digite o nome do aluno que quer buscar: ")
        encontrado = False

        for i in range(len(alunos)):
            if alunos[i] == busca:
                encontrado = True
                print("Aluno encontrado!")
                print("Nome:", alunos[i])
                print("Média atual:", medias[i])
                print("Situacao:", situacoes[i])
                n1 = float(input("Digite uma primeira nota: "))
                n2 = float(input("Digite uma segunda nota: "))
                media = (n1 + n2) / 2
                medias[i] = media
                if media < 7:
                    situacoes[i] = "Reprovado!"
                else:
                    situacoes[i] = "Aprovado!"
                print("===== DADOS ATUALIZADOS =====")
                print("Nome:", alunos[i])
                print("Nova média:", medias[i])
                print("Nova situação:", situacoes[i])

        if encontrado == False:
            print("Aluno não encontrado!")

    elif opcao == "4":
        print("===== REMOVER ALUNO =====")
        busca = input("Digite o nome do aluno que quer remover: ")
        encontrado = False

        for i in range(len(alunos)):
            if alunos [i] == busca:
                encontrado = True
                print("Aluno encontrado!")
                print("Nome:", alunos[i])
                print("Media:", medias[i])
                print("Situacao:", situacoes[i])

                alunos.pop(i)
                medias.pop(i)
                situacoes.pop(i)

                print("Aluno removido com sucesso!")
                break

        if encontrado == False:
            print("Aluno não encontrado!")

    elif opcao == "5":
        print("===== RELATÓRIO FINAL. =====")
        aprovados = 0
        reprovados = 0
        soma_medias = 0

        for i in range(len(alunos)):
            if situacoes[i] == "Aprovado!":
                aprovados += 1
            else:
                reprovados += 1

            soma_medias += medias[i]

        if len(alunos) > 0:
            media_turma = soma_medias/len(alunos)
            print("Média da turma:", media_turma)

            maior_media = medias[0]

            for i in range(len(alunos)):
                if medias[i] > maior_media:
                    maior_media = medias[i]

            menor_media = medias[0]

            for i in range(len(alunos)):
                if medias[i] < menor_media:
                    menor_media = medias[i]

            print("Maior média:", maior_media)
            print("Menor média:", menor_media)
            print("Total de aprovados:", aprovados)
            print("Total de reprovados:", reprovados)
            print("\n===== ALUNOS CADASTRADOS =====")

            for i in range(len(alunos)):
                print("Nome:",alunos [i], "| Média:", medias[i], "| Situação", situacoes[i])

        else:
            print("Nenhum aluno cadastrado!")


    elif opcao == "6":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida!")







    #descobrir a maior media
maior_media = medias[0]
for i in range(len(medias)):
    if medias[i] > maior_media:
        maior_media = medias[i]

menor_media = medias[0]
for i in range(len(medias)):
    if medias[i] < menor_media:
        menor_media = medias[i]



print("\n===== RELATÓRIO FINAL =====")

# variável de aprovados e reprovados, necessita para fazer a contagem de cada
aprovados = 0
reprovados = 0
soma_medias = 0


    # mostrar relatorio
for i in range(len(alunos)):
    print("Aluno:",alunos [i], "| Média:",medias [i],"|", situacoes[i])

    # conta os aprovados e reprovados
    if situacoes[i] == "Aprovado!":
        aprovados += 1
    else:
        reprovados += 1
    # acumular a contagem de cada media
    soma_medias += medias[i]
    media_turma = soma_medias/len(alunos)

print("==============================\n")
print(f"Aprovados: {aprovados}")
print(f"Reprovados: {reprovados}")
print(f"Média da turma: {media_turma}")
print(f"A maior média da turma é: {maior_media}")
print(f"A menor média da turma é: {menor_media}")


