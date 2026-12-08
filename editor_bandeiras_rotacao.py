import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image

# ------------------------------------------------------------
# CONFIGURACOES DA IMAGEM
# Cada posicao da matriz representa um pixel (um pequeno bloco).
# ------------------------------------------------------------
COLUNAS = 24
LINHAS = 16
TAMANHO_CELULA = 28

VERDE = "#009739"
AMARELO = "#FFDF00"
AZUL = "#002776"
BRANCO = "#FFFFFF"
PRETO = "#222222"

PALETA = [
    ("Verde", VERDE),
    ("Amarelo", AMARELO),
    ("Azul", AZUL),
    ("Branco", BRANCO),
    ("Preto", PRETO),
    ("Vermelho", "#FF0000"),
    ("Laranja", "#FF8800"),
    ("Roxo", "#800080"),
]

class EditorDeBandeiras:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Editor de Bandeiras - Pixels e Matrizes")
        self.janela.resizable(False, False)

        # A matriz guarda a cor de cada pixel.
        # matriz[linha][coluna] = cor em hexadecimal.
        self.matriz = [
            [BRANCO for _ in range(COLUNAS)]
            for _ in range(LINHAS)
        ]

        self.linhas = LINHAS
        self.colunas = COLUNAS
        self.cor_atual = VERDE
        self.retangulos = []

        self.criar_interface()
        self.bandeira_do_brasil()

    def criar_interface(self):
        titulo = ttk.Label(
            self.janela,
            text="EDITOR DE BANDEIRAS",
            font=("Segoe UI", 17, "bold")
        )
        titulo.pack(pady=(12, 2))

        subtitulo = ttk.Label(
            self.janela,
            text="Escolha uma cor e clique nos pixels para pintar."
        )
        subtitulo.pack(pady=(0, 10))

        painel = ttk.Frame(self.janela, padding=10)
        painel.pack()

        # Area de desenho: cada retangulo representa um pixel.
        largura = self.colunas * TAMANHO_CELULA
        altura = self.linhas * TAMANHO_CELULA

        self.canvas = tk.Canvas(
            painel,
            width=largura,
            height=altura,
            bg="white",
            highlightthickness=1,
            highlightbackground="#777777"
        )
        self.canvas.grid(row=0, column=0, columnspan=2)

        self.canvas.bind("<Button-1>", self.pintar_pixel)

        ttk.Label(
            painel,
            text="PALETA DE CORES",
            font=("Segoe UI", 10, "bold")
        ).grid(row=1, column=0, sticky="w", pady=(12, 5))

        paleta_frame = ttk.Frame(painel)
        paleta_frame.grid(row=2, column=0, sticky="w")

        for nome, cor in PALETA:
            botao = tk.Button(
                paleta_frame,
                text=nome,
                bg=cor,
                fg="black" if cor in (BRANCO, AMARELO) else "white",
                activebackground=cor,
                relief="raised",
                width=10,
                command=lambda c=cor: self.selecionar_cor(c)
            )
            botao.pack(side="left", padx=2, pady=2)

        acoes = ttk.Frame(painel)
        acoes.grid(row=3, column=0, sticky="w", pady=(12, 0))

        ttk.Button(
            acoes,
            text="Bandeira do Brasil",
            command=self.bandeira_do_brasil
        ).pack(side="left", padx=(0, 6))

        ttk.Button(
            acoes,
            text="Rotacionar 90° ↻",
            command=self.rotacionar_90
        ).pack(side="left", padx=6)

        ttk.Button(
            acoes,
            text="Limpar",
            command=self.limpar
        ).pack(side="left", padx=6)

        ttk.Button(
            acoes,
            text="Exportar PNG",
            command=self.exportar_png
        ).pack(side="left", padx=6)

        self.informacao = ttk.Label(
            painel,
            text="Cor selecionada: Verde | Clique em um pixel.",
            foreground="#333333"
        )
        self.informacao.grid(row=4, column=0, sticky="w", pady=(10, 0))

        self.desenhar_matriz()

    def desenhar_matriz(self):
        self.canvas.config(width=self.colunas * TAMANHO_CELULA,
                           height=self.linhas * TAMANHO_CELULA)
        self.canvas.delete("all")
        self.retangulos = []

        for linha in range(self.linhas):
            linha_retangulos = []

            for coluna in range(self.colunas):
                x1 = coluna * TAMANHO_CELULA
                y1 = linha * TAMANHO_CELULA
                x2 = x1 + TAMANHO_CELULA
                y2 = y1 + TAMANHO_CELULA

                retangulo = self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=self.matriz[linha][coluna],
                    outline="#B8B8B8",
                    width=1
                )
                linha_retangulos.append(retangulo)

            self.retangulos.append(linha_retangulos)

    def selecionar_cor(self, cor):
        self.cor_atual = cor
        self.informacao.config(
            text=f"Cor selecionada: {cor} | Clique em um pixel para pintar."
        )

    def pintar_pixel(self, evento):
        coluna = evento.x // TAMANHO_CELULA
        linha = evento.y // TAMANHO_CELULA

        # Verifica se o clique ocorreu dentro da matriz.
        if 0 <= linha < self.linhas and 0 <= coluna < self.colunas:
            # Altera o valor armazenado naquela posicao da matriz.
            self.matriz[linha][coluna] = self.cor_atual

            # Atualiza visualmente apenas o pixel clicado.
            self.canvas.itemconfig(
                self.retangulos[linha][coluna],
                fill=self.cor_atual
            )

            self.informacao.config(
                text=(
                    f"Pixel: linha {linha}, coluna {coluna} | "
                    f"Cor: {self.cor_atual}"
                )
            )

    def rotacionar_90(self):
        """
        Gira a matriz 90 graus no sentido horario.
        Uma matriz L x C passa a ter C x L elementos.

        nova[linha][coluna] = antiga[L - 1 - coluna][linha]
        """
        linhas_antigas = self.linhas
        colunas_antigas = self.colunas
        matriz_antiga = self.matriz

        nova_matriz = [
            [BRANCO for _ in range(linhas_antigas)]
            for _ in range(colunas_antigas)
        ]

        for linha in range(colunas_antigas):
            for coluna in range(linhas_antigas):
                nova_matriz[linha][coluna] = (
                    matriz_antiga[linhas_antigas - 1 - coluna][linha]
                )

        self.matriz = nova_matriz
        self.linhas = colunas_antigas
        self.colunas = linhas_antigas

        self.desenhar_matriz()
        self.informacao.config(
            text=(
                "Imagem rotacionada 90° no sentido horario. "
                f"Nova matriz: {self.linhas} linhas x {self.colunas} colunas."
            )
        )

    def bandeira_do_brasil(self):
        self.linhas = LINHAS
        self.colunas = COLUNAS
        self.matriz = [[BRANCO for _ in range(self.colunas)] for _ in range(self.linhas)]

        # Primeiro, toda a matriz recebe a cor verde.
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                self.matriz[linha][coluna] = VERDE

        # Coordenadas normalizadas: variam aproximadamente de 0 a 1.
        # Elas permitem desenhar as formas independentemente do tamanho.
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                x = coluna / (self.colunas - 1)
                y = linha / (self.linhas - 1)

                # Losango amarelo.
                distancia_losango = (
                    abs(x - 0.5) / 0.43 +
                    abs(y - 0.5) / 0.43
                )

                if distancia_losango <= 1:
                    self.matriz[linha][coluna] = AMARELO

                # Circulo azul no centro.
                distancia_centro = (
                    (x - 0.5) ** 2 +
                    (y - 0.5) ** 2
                )

                if distancia_centro <= 0.17 ** 2:
                    self.matriz[linha][coluna] = AZUL

                    # Faixa branca simplificada atravessando o circulo.
                    linha_faixa = 0.5 - 0.12 * (x - 0.5)
                    if abs(y - linha_faixa) <= 0.035:
                        self.matriz[linha][coluna] = BRANCO

        self.desenhar_matriz()
        self.informacao.config(
            text="Bandeira do Brasil carregada. Escolha uma cor para editar."
        )

    def limpar(self):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                self.matriz[linha][coluna] = BRANCO

        self.desenhar_matriz()
        self.informacao.config(
            text="Tela limpa. Escolha uma cor e comece a pintar."
        )

    def exportar_png(self):
        caminho = filedialog.asksaveasfilename(
            title="Salvar bandeira",
            defaultextension=".png",
            filetypes=[("Imagem PNG", "*.png")]
        )

        if not caminho:
            return

        # Cria uma imagem maior a partir da matriz de pixels.
        escala = 30
        imagem = Image.new(
            "RGB",
            (self.colunas * escala, self.linhas * escala),
            "white"
        )

        pixels = imagem.load()

        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                cor = self.matriz[linha][coluna]
                rgb = tuple(
                    int(cor[i:i + 2], 16)
                    for i in (1, 3, 5)
                )

                for dy in range(escala):
                    for dx in range(escala):
                        x = coluna * escala + dx
                        y = linha * escala + dy
                        pixels[x, y] = rgb

        imagem.save(caminho, "PNG")
        messagebox.showinfo(
            "Imagem salva",
            f"Sua bandeira foi salva em:\n{caminho}"
        )


if __name__ == "__main__":
    janela = tk.Tk()
    aplicativo = EditorDeBandeiras(janela)
    janela.mainloop()
