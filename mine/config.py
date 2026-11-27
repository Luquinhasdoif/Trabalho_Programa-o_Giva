



# COLORS (r, g, b)
import pygame
import os
import assets
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA_ESCURO = (40, 40, 40)
CINZA_CLARO = (100, 100, 100)
VERDE = (0, 255, 0)
VERDE_ESCURO = (0, 200, 0)
AZUL = (0, 0, 255)
VERMELHO = (255, 0, 0)
AMARELO = (255, 255, 0)
BGCOLOUR = CINZA_ESCURO

# game settings
TILESIZE = 32
ROWS = 15
COLS = 15
AMOUNT_MINES = 25
WIDTH = TILESIZE * ROWS
HEIGHT = TILESIZE * COLS
FPS = 60
TITLE = "Campo Minado"

tile_numbers = []
for i in range(1, 9):
    tile_numbers.append(pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", f"Tile{i}.png")), (TILESIZE, TILESIZE)))

tile_empty = pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", "TileEmpty.png")), (TILESIZE, TILESIZE))
tile_exploded = pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", "TileExploded.png")), (TILESIZE, TILESIZE))
tile_flag = pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", "TileFlag.png")), (TILESIZE, TILESIZE))
tile_mine = pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", "TileMine.png")), (TILESIZE, TILESIZE))
tile_unknown = pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", "TileUnknown.png")), (TILESIZE, TILESIZE))
tile_not_mine = pygame.transform.scale(pygame.image.load(os.path.join("C:\\Users\\Lucas Rafael\\Downloads\\Trabalho\\mine\\assets", "TileNotMine.png")), (TILESIZE, TILESIZE))



