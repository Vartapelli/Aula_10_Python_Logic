
import random

energia = 100
distancia = 0
inventario = []
clima = "Bom"
jogando = True

print("=== EXPLORADOR DA DIMENSÃO ZERO ===")

while jogando and energia > 0:
    print("\n==========================")
    print("DIMENSÃO ZERO")
    print(f"Energia: {energia}%")
    print(f"Distância: {distancia}km")
    print(f"Clima: {clima}")
    print("==========================")
    print("1. Explorar")
    print("2. Descansar")
    print("3. Desistir")

    escolha = input("Escolha: ")

    match escolha:
        case "1" :
           
            if energia > 20 and clima != "Tempestade":
                distancia += 10
                energia -= 15
                print("\n> Você avançou 10km!")

                evento = random.choice(["Nada", "Item", "Monstro"])

                if evento == "Nada":
                    print("> Nada aconteceu.")

                elif evento == "Item":
                    inventario.append("Espada")
                    print("> Você encontrou um Item!")
                    print("> Espada adicionada ao inventário.")

                elif evento == "Monstro":
                    print("> Um monstro apareceu!")

                    if "Espada" in inventario or energia > 50:
                        energia -= 20
                        print("> Você sobreviveu ao ataque!")
                        print("> Perdeu 20 de energia.")
                    else:
                        print("> Você não conseguiu sobreviver...")
                        jogando = False
            else:
                print("\n> Você não pode explorar agora.")
                print("> Motivo: pouca energia ou tempestade.")

        case "2":
            energia += 25
            if energia > 100:
                energia = 100

            clima = random.choice(["Bom", "Tempestade", "Frio"])

            print("\n> Você descansou e recuperou energia.")
            print(f"> Novo clima: {clima}")

        case "3":
            print("\n> Você desistiu da jornada.")
            jogando = False

        case _:
            print("\n> Opção inválida!")

    if distancia >= 50:
        print("\n Você encontrou o portal e escapou da Dimensão Zero!")
        jogando = False


if energia <= 0:
    print("\n Sua energia acabou.")
    print("Você se perdeu para sempre... Game Over.")