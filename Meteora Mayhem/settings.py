# Arquivo: settings.py
# Descrição: Contém todas as constantes e configurações do jogo de batalha de plataforma.

# --- Configurações da Tela ---
# Define a largura e altura da janela do jogo em pixels.
LARGURA = 1024
ALTURA = 768
# Define o título que aparecerá na barra da janela.
TITULO = "Meteora Mayhem"
# Define a taxa de quadros por segundo (Frames Per Second).
# Um valor mais alto significa animações mais suaves, mas exige mais do computador.
FPS = 60

# --- Cores (formato RGB) ---
# Define cores comuns para serem usadas em todo o jogo.
# Isso facilita a manutenção da paleta de cores do seu jogo.
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)
AZUL_CEU = (135, 206, 235) # Cor para o fundo do céu

# --- Configurações do Jogador ---
# Propriedades físicas e de jogabilidade do personagem.

# Movimento
PLAYER_ACC = 0.8  # Aceleração do jogador ao se mover
PLAYER_FRICTION = -0.15 # Atrito para fazer o jogador parar gradualmente
PLAYER_GRAVITY = 0.8 # Força da gravidade que afeta o jogador
PLAYER_JUMP_POWER = -20 # Força do pulo (valor negativo para ir para cima)

# Atributos de Combate
PLAYER_HEALTH = 100 # Vida inicial do jogador
PLAYER_ATTACK_DAMAGE = 10 # Dano causado por um ataque padrão
PLAYER_ATTACK_RANGE = 50 # Alcance do ataque em pixels
PLAYER_ATTACK_COOLDOWN = 400 # Tempo de espera entre ataques em milissegundos

# --- Propriedades das Plataformas ---
# Define camadas para renderização (sprites em camadas mais altas são desenhados por cima)
PLATFORM_LAYER = 2
PLAYER_LAYER = 3

# Define uma lista de tuplas para criar as plataformas estáticas do cenário.
# Formato de cada tupla: (posição_x, posição_y, largura, altura)
PLATFORM_LIST = [
    (0, ALTURA - 40, LARGURA, 40), # Chão principal
    (LARGURA / 2 - 100, ALTURA * 3 / 4, 200, 20),
    (125, ALTURA - 350, 150, 20),
    (350, 200, 100, 20)
]

# --- Assets (Recursos) ---
# Caminhos para as pastas de recursos, se você estiver organizando em subpastas.
SPRITES_DIR = 'assets/sprites'
SOUNDS_DIR = 'assets/sounds'

MUSICAS_DE_FUNDO = ["Meteora Mayhem\Assets\sounds\music\A Place For My Head(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\Faint(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\In the End(MP3_320K).mp3", "Meteora Mayhem\Assets\sounds\music\Heavy Is the Crown (Official Audio) - Linkin Park(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\IN MY REMAINS - Linkin Park (LIVING THINGS)(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\Linkin Park - Somewhere I Belong (Audio)(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\LOST IN THE ECHO (Official Lyric Video) - Linkin Park(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\Papercut(MP3_160K).mp3", "Meteora Mayhem\Assets\sounds\music\Two Faced (Official Music Video) - Linkin Park(MP3_160K).mp3"]