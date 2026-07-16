"""
=========================================================
CloudFly Engine
Camera System
=========================================================
"""

import pygame

from .config import *


class Camera:

    def __init__(self):

        # -------------------------------------------------
        # World Position
        # -------------------------------------------------

        self.x = INITIAL_CAMERA_X
        self.y = INITIAL_CAMERA_Y

        # -------------------------------------------------
        # Zoom
        # -------------------------------------------------

        self.zoom = INITIAL_ZOOM

        # -------------------------------------------------
        # Rotation (Future)
        # -------------------------------------------------

        self.rotation = 0

        # -------------------------------------------------
        # Movement Speed
        # -------------------------------------------------

        self.move_speed = CAMERA_MOVE_SPEED
        self.zoom_speed = CAMERA_ZOOM_SPEED

    # =====================================================
    # Update Camera
    # =====================================================

    def update(self):

        keys = pygame.key.get_pressed()

        # ---------------------------------------------
        # Move Camera
        # ---------------------------------------------

        if keys[pygame.K_LEFT]:
            self.x -= self.move_speed

        if keys[pygame.K_RIGHT]:
            self.x += self.move_speed

        if keys[pygame.K_UP]:
            self.y -= self.move_speed

        if keys[pygame.K_DOWN]:
            self.y += self.move_speed

        # ---------------------------------------------
        # Zoom
        # ---------------------------------------------

        if keys[pygame.K_EQUALS] or keys[pygame.K_KP_PLUS]:

            self.zoom += self.zoom_speed

        if keys[pygame.K_MINUS] or keys[pygame.K_KP_MINUS]:

            self.zoom -= self.zoom_speed

        # Clamp zoom

        self.zoom = max(
            MIN_ZOOM,
            min(
                MAX_ZOOM,
                self.zoom
            )
        )

    # =====================================================
    # Convert World Position → Screen Position
    # =====================================================

    def world_to_screen(self, world_x, world_y):

        screen_x = (world_x - self.x) * self.zoom
        screen_y = (world_y - self.y) * self.zoom

        return screen_x, screen_y

    # =====================================================
    # Apply Camera
    # =====================================================

    def apply(self, world_x, world_y):

        return self.world_to_screen(
            world_x,
            world_y
        )

    # =====================================================
    # Center Camera
    # =====================================================

    def center_on(self, x, y):

        self.x = x
        self.y = y

    # =====================================================
    # Move Camera
    # =====================================================

    def move(self, dx, dy):

        self.x += dx
        self.y += dy

    # =====================================================
    # Zoom Camera
    # =====================================================

    def zoom_in(self, amount):

        self.zoom += amount

        self.zoom = min(
            MAX_ZOOM,
            self.zoom
        )

    def zoom_out(self, amount):

        self.zoom -= amount

        self.zoom = max(
            MIN_ZOOM,
            self.zoom
        )

    # =====================================================
    # Reset
    # =====================================================

    def reset(self):

        self.x = INITIAL_CAMERA_X
        self.y = INITIAL_CAMERA_Y

        self.zoom = INITIAL_ZOOM

        self.rotation = 0

    # =====================================================
    # Debug Information
    # =====================================================

    def debug_info(self):

        return [
            f"Camera X : {self.x:.2f}",
            f"Camera Y : {self.y:.2f}",
            f"Zoom     : {self.zoom:.2f}",
            f"Rotation : {self.rotation:.2f}",
        ]