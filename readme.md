# Pedra, Papel e Tesoura em Python

Um jogo clássico de **Pedra, Papel e Tesoura** desenvolvido em Python para ser jogado diretamente no terminal. Este projeto foca em lógica de programação, manipulação de strings e controle de fluxo com loops aninhados.

## 🚀 Funcionalidades

* **Entrada Dinâmica:** Aceita comandos do usuário e trata entradas inválidas de forma amigável.
* **Lógica de Decisão:** Utiliza um dicionário de mapeamento para verificar o vencedor de forma eficiente e limpa.
* **Placar em Tempo Real:** Contador de vitórias, derrotas e empates mantido durante toda a sessão de jogo.
* **Interface Limpa:** Uso do módulo `os` para limpar o terminal entre as rodadas, melhorando a experiência visual.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* Biblioteca `random`: Para a escolha aleatória da máquina.
* Biblioteca `os`: Para manipulação e limpeza da tela do terminal.

## 🎮 Como Jogar

1.  Certifique-se de ter o Python instalado.
2.  Clone o repositório:
    ```bash
    git clone https://github.com/joaovitorsoaresrj/jogo-pedra-papel-tesoura.git
    ```
3.  Navegue até a pasta e execute o script:
    ```bash
    python jogo.py
    ```
4.  Digite **pedra**, **papel** ou **tesoura** quando solicitado e acompanhe o placar!

## 🧠 Estrutura de Decisão

O projeto utiliza uma estrutura de dados de "Vitorias" para determinar o resultado sem a necessidade de múltiplos blocos `if/else` complexos:

```python
vitorias = {
    "pedra": "tesoura",  # Pedra vence Tesoura
    "tesoura": "papel",  # Tesoura vence Papel
    "papel": "pedra"     # Papel vence Pedra
}