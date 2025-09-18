
Um clone simples do clássico **Flappy Bird**, desenvolvido em **Python** usando a biblioteca **Pygame**.  
Este projeto tem como objetivo **praticar programação, organização de código e uso de bibliotecas gráficas**.  
É uma versão minimalista, utilizando formas geométricas no lugar de sprites originais.

---
Funcionalidades:

- Controle do pássaro com a tecla **espaço**  
- Geração procedural de canos  
- Sistema de pontuação  
- Reinício automático em caso de colisão ou queda  
- Estrutura modularizada para facilitar manutenção e expansão  

---
Estrutura do Projeto:

flappybird/
│── main.py # Ponto de entrada do jogo
│── config.py # Configurações e constantes globais
│── utils.py # Funções auxiliares (ex: draw_window)
│
├── entities/ # Classes principais
│ ├── bird.py
│ └── pipe.py
│
├── assets/ # Pasta reservada para imagens, sons, fontes (futuramente)
│
├── README.md # Documentação do projeto
└── DISCLAIMER.md # Declaração de finalidade estudantil


---

Requisitos

- Python 3.9 ou superior  

Instalação das dependências:

pip install pygame

Como Executar:

No terminal, dentro da pasta do projeto:

python main.py


O jogo abrirá em uma janela do Pygame.
Use a barra de espaço para fazer o pássaro voar!
# Bird-Jump-Prototype-with-pygame
