import pygame
from pygame.math import Vector2
import random

import Utils.VARIABLE as VARIABLE

class PiouPiou(pygame.sprite.Sprite):
    def __init__(self, pos, game_area, color="red", orbit_center=None, orbit_radius=100, orbit_speed=0.05):
        super().__init__()
        
        base_image = pygame.image.load("Entities/Sprites/Pioupiou.png").convert_alpha()
        
        self.original_image = self.tint_image(base_image, pygame.Color(color))

        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=pos)
        
        self.position = Vector2(pos)
        self.velocity = Vector2(random.uniform(-1, 1), random.uniform(-1, 1)).normalize() * random.uniform(0.5, 2)
        self.game_area = game_area
        self.border_margin = 50
        
        # Paramètres pour l'orbite
        self.orbit_center = orbit_center  
        self.orbit_radius = orbit_radius  
        self.orbit_speed = orbit_speed    

    def tint_image(self, image, color):
        tinted_image = image.copy()
        tinted_image.fill(color, special_flags=pygame.BLEND_RGBA_MULT)
        return tinted_image

    def set_orbit_center(self, center, orbit_radius=100, orbit_speed=0.05):
        self.orbit_center = center
        self.orbit_radius = orbit_radius
        self.orbit_speed = orbit_speed

    def orbit(self):
        if self.orbit_center is None:
            return 

        offset = self.position - self.orbit_center
        if offset.length() == 0:
            offset = Vector2(1, 0)  
        
        current_distance = offset.length()
        radial_error = current_distance - self.orbit_radius
        radial_force = -radial_error * offset.normalize() * 0.01  
        
        tangent = Vector2(-offset.y, offset.x).normalize()
        tangential_force = tangent * self.orbit_speed
        
        self.velocity += radial_force + tangential_force

    def distance(self, other):
        return self.position.distance_to(other.position)
    
    def move_closer(self, boids):
        if not boids:
            return
        center = sum((b.position for b in boids), Vector2()) / len(boids)
        self.velocity += (center - self.position) * 0.01
    
    def move_with(self, boids):
        if not boids:
            return
        avg_velocity = sum((b.velocity for b in boids), Vector2()) / len(boids)
        self.velocity += (avg_velocity - self.velocity) * 0.025
    
    def move_away(self, boids, min_distance):
        if not boids:
            return
        repulsion = Vector2()
        for b in boids:
            if self.distance(b) < min_distance:
                repulsion += self.position - b.position
        self.velocity += repulsion * 0.05 

    def avoid_walls(self):
        margin = self.border_margin
        left, top, width, height = self.game_area
        right = left + width
        bottom = top + height

        if self.position.x < left + margin:
            self.velocity.x += VARIABLE.forceRepulsion * (margin - (self.position.x - left))
        elif self.position.x > right - margin:
            self.velocity.x -= VARIABLE.forceRepulsion * ((self.position.x - right) + margin)

        if self.position.y < top + margin:
            self.velocity.y += VARIABLE.forceRepulsion * (margin - (self.position.y - top))
        elif self.position.y > bottom - margin:
            self.velocity.y -= VARIABLE.forceRepulsion * ((self.position.y - bottom) + margin)

    def update(self):
        self.avoid_walls()
        self.orbit()  

        max_speed = 2
        if self.velocity.length() > max_speed:
            self.velocity.scale_to_length(max_speed)

        self.position += self.velocity
        self.rect.center = self.position
        
        self.image = pygame.transform.rotate(self.original_image, -self.velocity.angle_to(Vector2(1, 0)))
        self.rect = self.image.get_rect(center=self.position)
