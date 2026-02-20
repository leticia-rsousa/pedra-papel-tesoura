import random

# --- 1. Apresentação e Regras ---
print("-------------------------------------------------")
print("--- Jogo Pedra, Papel e Tesoura (Jogador vs Computador) ---")
print("-------------------------------------------------")
print("Bem-vindos! Cada jogador deve escolher uma das opções.")

opcoes_validas = ["pedra", "papel", "tesoura"]
print(f"Opções válidas: {opcoes_validas}")
print("-" * 49)

# --- 2. Entrada de dados do jogador e escolha aleatória do computador ---
print("Vamos jogar!")
jogada_jogador_inicial = input("Digite sua jogada: ")
jogada_jogador = jogada_jogador_inicial.lower().strip()

# Jogada do computador
jogada_pc = random.choice(opcoes_validas)

print("-" * 49)
print(f"Você escolheu: {jogada_jogador}")
print(f"Computador escolheu: {jogada_pc}")
print("-" * 49)

# --- 3. Lógica do Jogo e Resultado ---

# Verificando se as jogadas são válidas.
if jogada_jogador not in opcoes_validas:
    print("Ops, jogada inválida! Por favor, use apenas 'pedra', 'papel' ou 'tesoura'")

# Caso 1: Empate
elif jogada_jogador == jogada_pc:
    print("Resultado: Deu Empate!")

# Caso 2: Jogador vence
elif (jogada_jogador == "pedra" and jogada_pc == "tesoura") or \
     (jogada_jogador == "papel" and jogada_pc == "pedra") or \
     (jogada_jogador == "tesoura" and jogada_pc == "papel"):
     print("Resultado: Você venceu!")

# Caso 3: Computador vence
else:
    print("Resultado: Computador venceu!")

print("\n--- Fim de Jogo ---")
