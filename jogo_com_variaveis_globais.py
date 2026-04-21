import pygame

# INCIALIZAÇÃO DO JOGO
pygame.init()

# Cria a tela
tamanho_tela = (800,800)
tela = pygame.display.set_mode(tamanho_tela)

# Coloca o nome do jogo na janela
pygame.display.set_caption("Brick Breaker")

# Criação da bola
tamanho_bola = 15
# Cria um retângulo à 100px da esquerda e 500px do topo da tela, com o tamanho da bola
bola = pygame.Rect(100, 500, tamanho_bola, tamanho_bola)

# Criação do jogador
tamanho_jogador = 100
jogador = pygame.Rect(100, 700, tamanho_jogador, 15)

quant_blocos_linha = 8
quant_linhas = 5
quant_blocos = quant_blocos_linha * quant_linhas

# Função para posicionar os blocos na tela, retornando uma lista com os blocos
def criar_blocos(quant_blocos_linha, quant_linhas):
    # Pega os valores do tamanho da tela
    altura_tela = tamanho_tela[1]
    largura_tela = tamanho_tela[0]

    # Pega o tamanho de cada bloco
    largura_bloco = largura_tela/8 - 10
    altura_bloco = 15

    distancia_linhas = altura_bloco + 10

    # Lista que contém os blocos e as posições de cada um
    blocos = []

    # Cria cada linha de blocos
    for j in range(quant_linhas):
        # Criação e posicionamento de cada bloco na linha
        for i in range(quant_blocos_linha):
            # Criação do bloco (distância da lateral, distância do topo, largura do bloco, altura do bloco)
            bloco = pygame.Rect(5 + (i * (largura_bloco + 10)), 5 + (j * distancia_linhas), largura_bloco, altura_bloco)
            blocos.append(bloco)


    return blocos

# Dicionário contendo cores para os elementos do jogo
cores = {
    "branco": (255, 255, 255),
    "preto": (0, 0, 0),
    "amarelo": (255, 255, 0),
    "azul": (0, 0, 255),
    "verde": (0, 255, 0),
    "vermelho": (255, 0, 0)
}

# Variável para finalizar o jogo
fim_jogo = False

# Pontuação do jogador
pontuacao = 0

# Velocidade e direção de movimento da bola
movimento_bola = [1, -1]


# FUNÇÕES DO JOGO
# Função para movimentar o jogador
def movimentar_jogador(evento):
    # Se jogador pressionar a tecla
    if evento.type == pygame.KEYDOWN:
        # Movimenta pra direita se jogador estiver dentro da tela
        if evento.key == pygame.K_RIGHT and jogador.x + tamanho_jogador < tamanho_tela[0]:
            jogador.x += 2
        # Movimenta pra esquerda se jogador estiver dentro da tela
        if evento.key == pygame.K_LEFT and jogador.x > 0:
            jogador.x -= 2
    pass

# Função de movimento da bola
def movimentar_bola():
    movimento = movimento_bola

    # Muda a posição da bola de acordo com a velocidade e direção dela
    bola.x += movimento[0]
    bola.y += movimento[1]

    # Se a bola bate no lado direito ou esquerdo da tela, inverte o movimento (rebate)
    if bola.x <= 0 or bola.x >= tamanho_tela[0]:
        movimento[0] = movimento[0] * (-1)
    
    # Se a bola bate em cima, inverte o movimento (rebate)
    if bola.y <= 0:
        movimento[1] = movimento[1] * (-1)
    
    # Finaliza o jogo se bola bater no fundo da tela
    if bola.y >= tamanho_tela[1]:
        movimento = None

    # Se a bola colidiu no jogador, inverte o movimento
    if jogador.collidepoint(bola.x, bola.y):
        movimento[1] = movimento[1] * (-1)
    
    # Se a bola colidiu em algum bloco, inverte o movimento e deleta o bloco
    for bloco in blocos:
        if bloco.collidepoint(bola.x, bola.y):
            movimento[1] = movimento[1] * (-1)
            blocos.remove(bloco)
            
    return movimento

def atualizar_pontuacao(pontuacao):
    # Cria a fonte e tamanho dela
    fonte = pygame.font.Font(None, 30)

    # Cria o texto, a "suavidade da letra" e a cor
    texto = fonte.render(f"Pontuação: {pontuacao}", 1, cores["amarelo"])

    # Coloca o texto na tela, com as coordenadas
    tela.blit(texto, (0, 780))

    # Se pontuação for igual à quantidade de blocos, termina o jogo
    if pontuacao >= quant_blocos:
        return True
    else:
        return False




# DESENHO DO JOGO NA TELA
# Função que inicia o jogo
def desenhar_inicio_jogo():
    # Preenche a tela com fundo preto
    tela.fill(cores["preto"])

    # Desenha o jogador na tela
    pygame.draw.rect(tela, cores["azul"], jogador)

    # Desenha a bola na tela
    pygame.draw.rect(tela, cores["branco"], bola)

# Função que desenha os blocos na tela
def desenhar_blocos(blocos):
    for bloco in blocos:
        pygame.draw.rect(tela, cores["verde"], bloco)


desenhar_inicio_jogo()
blocos = criar_blocos(quant_blocos_linha, quant_linhas)
desenhar_blocos(blocos)

# LOOP INFINITO

# Enquanto fim do jogo for falso
while not fim_jogo:
    # Desenha a tela a cada início do loop
    desenhar_inicio_jogo()

    # Desenha os blocos a cada início do loop 
    desenhar_blocos(blocos)

    # Chama função de movimento da bola
    movimentar_bola()

    fim_jogo = atualizar_pontuacao(quant_blocos-len(blocos))

    # Se não há movimento da bola, termina o jogo
    movimento_bola = movimentar_bola()
    if not movimento_bola:
        fim_jogo = True

    # Pega cada evento no jogo
    for evento in pygame.event.get():
        # Se evento for de fechar, fecha o jogo
        if evento.type == pygame.QUIT:
            fim_jogo = True

    # Chama a função de movimento do jogador
    movimentar_jogador(evento)
    
    # Roda o loop a cada 1 milisegundo
    pygame.time.wait(1)

    # Atualiza a tela do jogo
    pygame.display.flip()

# Fecha o jogo no final do loop
pygame.quit()