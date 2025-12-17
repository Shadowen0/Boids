import pygame
import random
import time

from BirdGroup import BirdGroupe
import Utils.VARIABLE as VARIABLE

def main():
    pygame.init()
    
    game_area = pygame.Rect(60, 60, 520, 360)
    game_area_color = pygame.Color('aquamarine2')
    screen = pygame.display.set_mode(VARIABLE.SCREEN_SIZE)
    clock = pygame.time.Clock()
    
    birdGroup1 = BirdGroupe(movementArea=game_area, drawingScreen=screen)
    birdGroup2 = BirdGroupe(movementArea=game_area, drawingScreen=screen, color="limegreen")
    birdGroup3 = BirdGroupe(movementArea=game_area, drawingScreen=screen, color='seagreen')
    birdGroup4 = BirdGroupe(movementArea=game_area, drawingScreen=screen, color='forestgreen')
    
    flag_image = pygame.image.load("./Entities/Sprites/RedFlag.png")
    flag_position = None

    done = False

    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                orbit_center = pygame.Vector2(event.pos)
                birdGroup1.setRotation(orbit_center=orbit_center)
                birdGroup2.setRotation(orbit_center=orbit_center)
                birdGroup3.setRotation(orbit_center=orbit_center)
                birdGroup4.setRotation(orbit_center=orbit_center)
                flag_position = orbit_center

        keys = pygame.key.get_pressed()
        if keys[pygame.K_z]:
            birdGroup1.addSprite()
        if keys[pygame.K_s]:
            birdGroup2.addSprite()
        if keys[pygame.K_d]:
            birdGroup3.addSprite()
        if keys[pygame.K_q]:
            birdGroup4.addSprite()

        screen.fill((30, 30, 30))

        font = pygame.font.SysFont("Arial", 18, bold=True)
        fps = str(int(clock.get_fps()))
        
        entityCount = (
            birdGroup1.entityCount +
            birdGroup2.entityCount +
            birdGroup3.entityCount +
            birdGroup4.entityCount
        )
        
        fps_text = font.render("FPS : " + fps + " Entity count : " + str(entityCount), True, pygame.Color("aquamarine2"))
        screen.blit(fps_text, (0, 0))
        
        pygame.draw.rect(screen, game_area_color, game_area, 2)
        
        if flag_position:
            screen.blit(flag_image, flag_position - pygame.Vector2(flag_image.get_width() // 2, flag_image.get_height() // 2))
        
        birdGroup1.update()
        birdGroup2.update()
        birdGroup3.update()
        birdGroup4.update()
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == '__main__':
    main()
    pygame.quit()


