import time
from modulo.notas_escolares import *

# Saudação inicial
nome, matricula = saudacao()

notas = None
media = None
situacao = None
media_final = None

while True:
    menu()  # Exibe o menu
    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        notas = registrar_notas()
        print(f"📌 Notas registradas: {notas}")
        time.sleep(1)

    elif opcao == "2":
        if notas:
            media = calcular_media(*notas)
            print(f"📊 Média calculada: {media:.2f}")
        else:
            print("⚠️ Primeiro registre as notas!")
        time.sleep(1)

    elif opcao == "3":
        if media is not None:
            situacao, media_final = classificacao(media)
            print(f"\n📌 Situação: {situacao}")
            print(f"📊 Média final: {media_final:.2f}")

            if situacao == "Recuperação":
                print("\n⚠️ Você precisa fazer a recuperação! Escolha a opção 4.")

        else:
            print("⚠️ Primeiro calcule a média!")
        time.sleep(1)

    elif opcao == "4":
        if media is not None and 4 <= media < 7:  # 🔹 Agora a recuperação é permitida para médias entre 4 e 7
            situacao, media_final = recuperacao(media)
            print(f"\n📌 Situação final após recuperação: {situacao}")
            print(f"📊 Média final: {media_final:.2f}")
        else:
            print("⚠️ Você não precisa de recuperação ou não calculou sua média ainda.")
        time.sleep(1)

    elif opcao == "5":
        fim()
        break  # Sai do loop e encerra o programa

    else:
        print("⚠️ Opção inválida! Escolha uma opção do menu.")
    time.sleep(1)  # Pequena pausa antes do menu reaparecer.