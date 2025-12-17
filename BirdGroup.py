import pygame
from Entities.PiouPiou import PiouPiou;

import Utils.VARIABLE as VARIABLE

class BirdGroupe (pygame.sprite.Group):
    
    def __init__(self,movementArea:pygame.Rect, drawingScreen, color:str='aquamarine2', entityLimit:int=VARIABLE.DefaultEntityLimit):
        super().__init__()
        
        self.movementArea:pygame.Rect = movementArea
        self.entityCount:int = 0
        self.color:str = color
        self.entityLimit:int = entityLimit
        self.drawingScreen = drawingScreen
    
    def update(self):
        sprites = self.sprites()
        
        for prey in sprites:
            closeBoids = []
            for otherBoid in sprites:
                if otherBoid == prey:
                    continue
                distance = prey.distance(otherBoid)
                if distance < 200:
                    closeBoids.append(otherBoid)

            prey.move_closer(closeBoids)
            prey.move_with(closeBoids)
            prey.move_away(closeBoids, 20)

            prey.update()
        
        self.draw(self.drawingScreen)
        
    def addSprite(self):
           
        if self.entityCount >= self.entityLimit:
            firstSprite:pygame.sprite = self.sprites()[0]    
            self.remove(firstSprite)
            self.entityCount -= 1
        
        sprite = PiouPiou(self.movementArea.center, self.movementArea, color=self.color)
        self.add(sprite)
        self.entityCount += 1
        
    def setRotation(self, orbit_center ,orbit_radius:int=50, orbit_speed:int=0.1):
        for sprite in self.sprites():
            sprite.set_orbit_center(orbit_center, orbit_radius, orbit_speed)
        