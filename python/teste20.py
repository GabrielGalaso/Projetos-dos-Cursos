import pygame
import time


pygame.init()


try:
    pygame.mixer.music.load("musica.mp3")
    print("Arquivo de música carregado com sucesso.")
except pygame.error as e:
    print(f"Erro ao carregar o arquivo de música: {e}")
    pygame.quit()
    exit()


pygame.mixer.music.play()
print("Reprodução da música iniciada.")


time.sleep(60)

pygame.quit()
print("Programa encerrado.")
