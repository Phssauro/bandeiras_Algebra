# 🎨 Editor de Bandeiras — Álgebra Linear na Prática

Um editor gráfico desenvolvido em Python para demonstrar, de maneira prática e visual, como os conceitos de **Álgebra Linear estão presentes na representação e edição de imagens digitais**.

O projeto permite criar e editar bandeiras por meio de uma grade de pixels, utilizando cores RGB, matrizes e operações de transformação, como a rotação de imagens.

## 📚 Sobre o projeto

Este projeto foi desenvolvido como parte do seminário **“Álgebra Linear na prática: Como computadores enxergam e editam imagens”**.

A proposta é demonstrar como um computador representa uma imagem digital matematicamente. Para isso, o programa utiliza uma matriz bidimensional na qual cada posição representa um pixel que pode receber uma determinada cor.

Dessa forma, conceitos matemáticos que podem parecer abstratos são apresentados por meio de uma aplicação interativa.

## ✨ Funcionalidades

- **Pintura de pixels:** selecione uma cor e clique nas células para pintar a bandeira.
- **Paleta de cores:** escolha diferentes cores para compor sua imagem.
- **Bandeira brasileira:** modelo inicial simplificado para facilitar a demonstração.
- **Rotação de 90°:** reorganiza os pixels da matriz para girar a imagem no sentido horário.
- **Limpar tela:** permite reiniciar a criação.
- **Exportar imagem:** salva o resultado em formato PNG.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem de programação |
| Tkinter | Criação da interface gráfica |
| Pillow (PIL) | Manipulação e exportação de imagens |
| Matrizes | Representação dos pixels |
| RGB | Representação das cores |

## 💻 Como executar o projeto

### 1. Pré-requisitos

Antes de começar, é necessário ter instalado:

- [Python](https://www.python.org/downloads/)
- [Visual Studio Code](https://code.visualstudio.com/)
- Extensão Python da Microsoft no VS Code.

### 2. Clonar o repositório

Abra o terminal e execute:

```bash
git clone https://github.com/SEU-USUARIO/editor-bandeiras.git
```

Entre na pasta do projeto:

```bash
cd editor-bandeiras
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar a biblioteca Pillow

```bash
python -m pip install Pillow
```

> O Tkinter geralmente já acompanha a instalação do Python para Windows.

### 5. Executar a aplicação

```bash
python editor_bandeiras_rotacao.py
```

## 🧮 Relação com a Álgebra Linear

O projeto utiliza alguns conceitos fundamentais da Álgebra Linear para demonstrar como imagens digitais podem ser representadas e manipuladas.

### 1. Matrizes e pixels

A imagem é representada por uma matriz de linhas e colunas. Cada posição corresponde a um pixel.

Por exemplo:

```text
[
  [0, 0, 1],
  [0, 1, 1],
  [1, 1, 0]
]
```

Essa matriz representa uma grade de pixels. Os valores podem indicar diferentes cores ou estados de preenchimento.

### 2. Cores RGB

Cada pixel pode ser representado por três valores:

- R: intensidade da cor vermelha.
- G: intensidade da cor verde.
- B: intensidade da cor azul.

Cada componente varia de 0 a 255.

Exemplo:

```python
vermelho = (255, 0, 0)
verde = (0, 255, 0)
azul = (0, 0, 255)
```

A combinação desses três canais permite representar diversas cores.

### 3. Transformações de matrizes

A função de rotação demonstra como os elementos de uma matriz podem ser reorganizados para transformar uma imagem.

Ao rotacionar a bandeira em 90 graus no sentido horário, as posições dos pixels são alteradas, mantendo suas respectivas cores.

Essa operação demonstra uma aplicação prática das transformações geométricas e da manipulação de matrizes.

## 📷 Demonstração

O programa possui uma interface gráfica simples, permitindo que o usuário pinte os pixels, experimente diferentes combinações de cores, rotacione a imagem e exporte o resultado.

## 🎯 Objetivo educacional

Mais do que criar um editor de imagens, o objetivo deste projeto é demonstrar que conceitos da Álgebra Linear estão presentes em tecnologias utilizadas diariamente.

A representação de imagens por matrizes, a composição de cores por RGB e as transformações geométricas são exemplos de como a matemática contribui para o funcionamento de editores de imagem, câmeras digitais, jogos e sistemas de visão computacional.

---

**Projeto acadêmico desenvolvido para fins educacionais — Ciência da Computação.**
