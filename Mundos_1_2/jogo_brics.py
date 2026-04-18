import pygame
import random
import time

# --- 1. CONFIGURAÇÃO INICIAL ---
LARGURA_TELA = 400
ALTURA_TELA = 600
TAMANHO_BLOCO = 20
COLUNAS = LARGURA_TELA // TAMANHO_BLOCO
LINHAS = ALTURA_TELA // TAMANHO_BLOCO

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
AZUL = (0, 100, 255)  # Cor do Jogador
VERMELHO = (200, 0, 0)  # Cor da Parede
VERDE = (0, 200, 0)  # Cor do Projétil
CINZA_CLARO = (50, 50, 50)

# Inicialização
pygame.init()
TELA = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Wall Blocker")
RELOGIO = pygame.time.Clock()
FPS = 30
FONTE = pygame.font.Font(None, 36)

# --- Variáveis do Jogo ---
coluna_jogador = COLUNAS // 2
rodando = True
game_over = False

# Grade de Jogo (Matriz) - Inicializa com zeros (0 = vazio)
# Usaremos 1 para blocos da Parede
GRADE = [[0 for _ in range(COLUNAS)] for _ in range(LINHAS)]

# Variáveis do Projétil
# Variáveis do Projétil
proj_ativo = False
proj_coluna = 0
proj_linha = 0 # Esta agora será a coordenada Y (inteira) da GRADE
proj_velocidade_cont = 0 # Contador para controlar a subida
TICKS_POR_BLOCO = 5 # O projétil se move 1 bloco a cada 5 frames (ajuste este valor)

# Temporizador para a Parede descer
tempo_ultima_descida = time.time()
INTERVALO_DESCIDA = 3.0  # A parede desce a cada 3 segundos (ajuste para a dificuldade)


# --- 2. FUNÇÕES DE UTILIDADE ---

def desenhar_bloco(x, y, cor):
    """Desenha um bloco na tela nas coordenadas de grade (x, y)."""
    rect = pygame.Rect(
        x * TAMANHO_BLOCO,
        y * TAMANHO_BLOCO,
        TAMANHO_BLOCO,
        TAMANHO_BLOCO
    )
    pygame.draw.rect(TELA, cor, rect, 0)
    # Desenha a borda
    pygame.draw.rect(TELA, CINZA_CLARO, rect, 1)


def obter_posicoes_jogador(col_ancora):
    """Retorna as coordenadas (coluna, linha) dos 4 blocos do jogador."""
    linha_base = LINHAS - 1
    linha_superior = LINHAS - 2
    return [
        (col_ancora - 1, linha_base),  # Base Esquerda
        (col_ancora, linha_base),  # Base Central
        (col_ancora + 1, linha_base),  # Base Direita
        (col_ancora, linha_superior),  # Bloco de Lançamento
    ]


# --- 3. LÓGICA DA PAREDE ---

def gerar_linha_parede():
    """Cria uma nova linha com 1 ou 2 buracos aleatórios (0)."""
    nova_linha = [1] * COLUNAS  # 1 = Bloco preenchido

    # Define o número de buracos (1 ou 2)
    num_buracos = random.choice([1, 2])

    # Escolhe posições aleatórias e únicas para os buracos
    posicoes_buracos = random.sample(range(COLUNAS), num_buracos)

    for pos in posicoes_buracos:
        nova_linha[pos] = 0  # 0 = Vazio (Buraco)

    return nova_linha


def descer_parede():
    """Move todos os blocos da GRADE uma linha para baixo e adiciona uma nova linha no topo."""
    global GRADE, game_over

    # 1. Checa a condição de Fim de Jogo
    # A parede está prestes a descer para a LINHA_JOGADOR_SUPERIOR (LINHAS - 2)?
    if 1 in GRADE[LINHAS - 3]:  # Se há algum bloco na linha acima da área de lançamento
        game_over = True
        return

    # 2. Desloca a grade para baixo (ignora a última linha, que sempre deve ser vazia no array GRADE)
    # A linha LINHAS - 1 é a base da tela, mas a área do jogador começa em LINHAS - 2
    for y in range(LINHAS - 2, 0, -1):
        GRADE[y] = GRADE[y - 1]

    # 3. Adiciona a nova linha no topo
    GRADE[0] = gerar_linha_parede()


def verificar_e_eliminar_linhas():
    """Verifica se alguma linha está completa (sem 0) e a remove."""
    global GRADE

    linhas_a_remover = []

    # Percorre todas as linhas, exceto as duas últimas (área do jogador)
    for y in range(LINHAS - 2):
        # Se a linha não contém 0, ela está completa
        if 0 not in GRADE[y]:
            linhas_a_remover.append(y)

    if linhas_a_remover:
        # Cria uma nova grade sem as linhas completas
        nova_grade = [GRADE[y] for y in range(LINHAS - 2) if y not in linhas_a_remover]

        # Preenche o topo com novas linhas vazias (0) para compensar as linhas removidas
        num_vazias = len(linhas_a_remover)
        linhas_vazias = [[0] * COLUNAS for _ in range(num_vazias)]

        # Junta as linhas vazias no topo com o restante da grade e as duas últimas linhas vazias
        GRADE = linhas_vazias + nova_grade + [[0] * COLUNAS, [0] * COLUNAS]
        return len(linhas_a_remover)
    return 0


# --- 4. LÓGICA DO PROJÉTIL ---

def lancar_bloco(coluna):
    """Inicializa o projétil na posição superior do jogador."""
    global proj_ativo, proj_coluna, proj_linha

    if not proj_ativo:
        proj_ativo = True
        proj_coluna = coluna
        proj_linha = LINHAS - 2  # Sai da linha superior do jogador


def atualizar_proj_e_colidir():
    """Move o projétil para cima e checa por colisão com a Parede."""
    global proj_ativo, proj_linha, proj_velocidade_cont, GRADE

    if proj_ativo:
        proj_velocidade_cont += 1

        # Apenas move o projétil após o número de ticks definido
        if proj_velocidade_cont >= TICKS_POR_BLOCO:
            proj_velocidade_cont = 0

            # Posição alvo: a linha imediatamente acima
            y_alvo = proj_linha - 1

            # 1. Checa se o projétil atingiu o topo do tabuleiro
            if y_alvo < 0:
                proj_ativo = False  # Desativa, não pode passar do topo
                return

            # 2. Checa colisão ou encaixe na posição alvo (y_alvo, proj_coluna)

            # Colisão (Se houver bloco preenchido '1' na posição alvo)
            if GRADE[y_alvo][proj_coluna] == 1:
                # Forma uma nova linha: o projétil para *abaixo* da colisão
                y_final = proj_linha  # Posição atual do projétil, antes de subir

                # Se a posição for válida, encaixa o bloco
                if 0 <= y_final < LINHAS - 2:  # Evita escrever sobre a área do jogador
                    GRADE[y_final][proj_coluna] = 1

                proj_ativo = False
                verificar_e_eliminar_linhas()
                return

            # Encaixe (Se a posição alvo for um buraco '0')
            elif GRADE[y_alvo][proj_coluna] == 0:
                # Preenche o buraco e para o projétil
                GRADE[y_alvo][proj_coluna] = 1

                proj_ativo = False
                verificar_e_eliminar_linhas()
                return

            # 3. Se não houver colisão nem encaixe, o projétil sobe uma linha
            proj_linha = y_alvo


# --- 5. FUNÇÃO PRINCIPAL DE DESENHO ---

def desenhar_jogo():
    TELA.fill(PRETO)

    # Desenha a GRADE (Parede)
    for y in range(LINHAS):
        for x in range(COLUNAS):
            if GRADE[y][x] != 0:
                desenhar_bloco(x, y, VERMELHO)  # Parede em Vermelho

    # Desenha o JOGADOR
    for (x, y) in obter_posicoes_jogador(coluna_jogador):
        if 0 <= x < COLUNAS and 0 <= y < LINHAS:
            desenhar_bloco(x, y, AZUL)

    # Desenha o PROJÉTIL (se ativo)
    if proj_ativo:
        desenhar_bloco(proj_coluna, int(proj_linha), VERDE)

    # Desenha a mensagem de Game Over
    if game_over:
        texto = FONTE.render("GAME OVER", True, BRANCO)
        texto_rect = texto.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2))
        TELA.blit(texto, texto_rect)

    pygame.display.flip()


# --- 6. LOOP PRINCIPAL DO JOGO ---
while rodando:
    agora = time.time()

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if not game_over:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    # Checa se o movimento é válido (a âncora deve estar em col >= 1)
                    if coluna_jogador > 1:
                        coluna_jogador -= 1

                if evento.key == pygame.K_RIGHT:
                    # Checa se o movimento é válido (a âncora deve estar em col <= COLUNAS - 2)
                    if coluna_jogador < COLUNAS - 2:
                        coluna_jogador += 1

                if evento.key == pygame.K_SPACE:
                    # Lança o bloco APENAS se nenhum projétil estiver ativo
                    if not proj_ativo:
                        # O projétil sai da coluna central do jogador
                        lancar_bloco(coluna_jogador)

    if not game_over:
        # Lógica do Jogo

        # 1. Atualiza o projétil
        atualizar_proj_e_colidir()

        # 2. Faz a parede descer periodicamente
        if agora - tempo_ultima_descida > INTERVALO_DESCIDA:
            descer_parede()
            tempo_ultima_descida = agora

    # Desenhar tudo
    desenhar_jogo()

    # Limitar o FPS
    RELOGIO.tick(FPS)

pygame.quit()


