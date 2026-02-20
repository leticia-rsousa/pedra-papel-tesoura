## Pedra, Papel e Tesoura - Jogador vs Computador
**Descrição Geral** 📄<br>
Projeto do clássico jogo Pedra, Papel e Tesoura, onde o usuário joga contra o computador. O sistema utiliza Python e demonstra conceitos de **entrada de dados, lógica condicional e escolhas aleatórias**, oferecendo uma experiência interativa e divertida.

---
**Objetivo** 🎯 <br> 
O objetivo principal do projeto é fornecer uma experiência interativa de jogo, permitindo que o usuário desafie o computador enquanto aprende conceitos básicos de programação. O projeto também serve como exemplo de organização de código e boas práticas iniciais.

---
**Tecnologias Utilizadas** 💻 <br>
* ***Python*** - linguagem principal.
* ***Módulo random*** – para gerar jogadas aleatórias do computador.
* ***Funções built-in** – input(), print(), lower(), strip().
* ***Estruturas condicionais*** – if, elif, else para determinar o resultado do jogo.

---
**Arquitetura e Estrutura do Código** 🧱 <br><br>
***1. Script Principal (pedra_papel_tesoura.py)*** <br>
Responsável por:
* ***Exibição de mensagens de boas-vindas e regras do jogo.*** 
* ***Entrada da jogada do usuário.***
* ***Geração aleatória da jogada do computador usando random.choice().***
* ***Tratamento das entradas do usuário (remoção de espaços e conversão para minúsculas).***
* ***Avaliação do resultado com base nas regras clássicas do jogo.***
* ***Exibição do resultado final na tela.*** 

***2. Lógica do Jogo*** <br>
Define todas as regras de vitória, empate ou derrota:
* ***Pedra vence Tesoura.*** 
* ***Tesoura vence Papel.***
* ***Papel vence Pedra.***
* ***Empate quando jogadas são iguais.***

---
**Conceitos e Funcionalidades Demonstradas** 🔍 <br><br>
✅ ***Entrada e saída de dados:*** <br>
Uso de **input()** para capturar a jogada do usuário e **print()** para exibir informações.

✅***Tratamento de strings:*** <br>
Uso de **lower()** e **strip()** para normalizar a entrada e evitar erros de digitação.

✅***Estruturas condicionais:*** <br>
Uso de **if, elif, else** para determinar vitória, derrota ou empate.

✅***Randomização:*** <br>
Uso do módulo **random** para simular a jogada do computador, garantindo partidas imprevisíveis.

✅***Boas práticas de código:*** <br>
O código está organizado em seções com comentários claros, facilitando entendimento e manutenção.

---
**Como Executar o Projeto** ▶️ <br><br>
***1. Execute o script:*** <br>
```python pedra_papel_tesoura.py```

***2. Digite sua jogada quando solicitado:*** <br>
```pedra, papel ou tesoura.```

***3. Veja o resultado da rodada contra o computador.*** <br>

***Exemplo de Uso:*** <br>
```
Digite sua jogada: pedra
Você escolheu: pedra
Computador escolheu: tesoura
Resultado: Você venceu!
```

---
**Conclusão** 📌 <br>
Este projeto apresenta uma implementação funcional do **jogo Pedra, Papel e Tesoura**, utilizando conceitos de **entrada de dados, estruturas condicionais e geração de escolhas aleatórias** em Python. O código está organizado de forma clara, permitindo partidas interativas contra o computador e demonstrando boas práticas de programação.
