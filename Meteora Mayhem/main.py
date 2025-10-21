import pygame
from settings import *
import random
import time

# Inicializa o Pygame
pygame.init()

# Cria a tela do jogo
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO)

# Relógio para controlar a taxa de quadros por segundo (FPS)
relogio = pygame.time.Clock()

# Música de fundo
MUSICAS_DE_FUNDO_MENU = [4, 5, 6]
random.shuffle(MUSICAS_DE_FUNDO_MENU)  # Embaralha a lista de músicas
pygame.mixer.music.load(MUSICAS_DE_FUNDO[MUSICAS_DE_FUNDO_MENU[0]])
pygame.mixer.music.play()
pygame.mixer.music.set_volume(0.5)  # Define o volume da música de fundo

#Estados do jogo
ESTADO_MENU = 0
ESTADO_JOGO = 1
ESTADO_PAUSA = 2
ESTADO_FIM = 3

# Variável para armazenar o estado atual do jogo
estado_jogo = ESTADO_MENU

# Função para desenhar o menu principal
def desenhar_menu():

    img_menu = pygame.image.load('Meteora Mayhem/Assets/backgrounds/background_menu.jpg')
    img_menu = pygame.transform.scale(img_menu, (LARGURA, ALTURA))
    tela.blit(img_menu, (0, 0))  # Desenha a imagem de fundo do menu
    
    fonte = pygame.font.SysFont('impact', 78)
    texto = fonte.render("Meteora Mayhem", True, BRANCO)
    texto_borda = fonte.render("Meteora Mayhem", True, PRETO)
    tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, ALTURA // 4))
    tela.blit(texto_borda, (LARGURA // 2 - texto_borda.get_width() // 2 + 2, ALTURA // 4 + 2))
    
    fonte = pygame.font.Font(None, 36)
    texto_iniciar = fonte.render("Pressione ENTER para Iniciar", True, BRANCO)
    tela.blit(texto_iniciar, (LARGURA // 2 - texto_iniciar.get_width() // 2, ALTURA // 2))
    texto_sair = fonte.render("Pressione ESC para Sair", True, BRANCO)
    tela.blit(texto_sair, (LARGURA // 2 - texto_sair.get_width() // 2, ALTURA // 2 + 50))


# Loop principal do jogo
rodando = True
while rodando:
    # Mantém o loop na velocidade correta
    relogio.tick(FPS)

    # Processa os eventos (entradas do teclado, mouse, etc.)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    if estado_jogo == ESTADO_MENU:
        desenhar_menu()
        
        # Verifica se a tecla ENTER foi pressionada
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_RETURN]:
            estado_jogo = ESTADO_JOGO
            pygame.mixer.music.stop()
        elif teclas[pygame.K_ESCAPE]:
            rodando = False

    # Atualiza a tela para exibir o que foi desenhado
    pygame.display.flip()

pygame.quit()