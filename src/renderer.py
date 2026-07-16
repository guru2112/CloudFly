"""
=========================================================
CloudFly Engine
Renderer
=========================================================
"""

import pygame

from .config import *


class Renderer:

    def __init__(self, screen):

        self.screen = screen

        # Cache scaled images
        self.scale_cache = {}

    # =====================================================
    # Clear Screen
    # =====================================================

    def clear(self):

        self.screen.fill(BACKGROUND_COLOR)

    # =====================================================
    # Draw Image
    # =====================================================

    def draw(
        self,
        image,
        camera,
        x=0,
        y=0,
        scale=1.0,
        alpha=255,
        rotation=0,
        center=False,
    ):

        if image is None:
            return

        width = image.get_width()
        height = image.get_height()

        new_width = max(1, int(width * scale))
        new_height = max(1, int(height * scale))

        cache_key = (id(image), new_width, new_height)

        if cache_key not in self.scale_cache:

            scaled = pygame.transform.smoothscale(
                image,
                (new_width, new_height)
            )

            self.scale_cache[cache_key] = scaled

        else:

            scaled = self.scale_cache[cache_key]

        if rotation != 0:

            scaled = pygame.transform.rotate(
                scaled,
                rotation
            )

        scaled.set_alpha(alpha)

        rect = scaled.get_rect()

        if center:

            rect.center = (x, y)

        else:

            rect.topleft = (x, y)

        self.screen.blit(
            scaled,
            rect
        )

    # =====================================================
    # Draw Fullscreen Image
    # =====================================================

    def draw_fullscreen(self, image):

        if image is None:
            return

        scaled = pygame.transform.smoothscale(
            image,
            WINDOW_SIZE
        )

        self.screen.blit(
            scaled,
            (0, 0)
        )

    # =====================================================
    # Draw Fit (Keep Aspect Ratio)
    # =====================================================

    def draw_fit(self, image):

        if image is None:
            return

        iw = image.get_width()
        ih = image.get_height()

        sx = WINDOW_WIDTH / iw
        sy = WINDOW_HEIGHT / ih

        scale = min(sx, sy)

        width = int(iw * scale)
        height = int(ih * scale)

        img = pygame.transform.smoothscale(
            image,
            (width, height)
        )

        x = (WINDOW_WIDTH - width) // 2
        y = (WINDOW_HEIGHT - height) // 2

        self.screen.blit(
            img,
            (x, y)
        )

    # =====================================================
    # Draw Fill (Crop Like CSS Cover)
    # =====================================================

    def draw_fill(self, image):

        if image is None:
            return

        iw = image.get_width()
        ih = image.get_height()

        sx = WINDOW_WIDTH / iw
        sy = WINDOW_HEIGHT / ih

        scale = max(sx, sy)

        width = int(iw * scale)
        height = int(ih * scale)

        img = pygame.transform.smoothscale(
            image,
            (width, height)
        )

        x = (WINDOW_WIDTH - width) // 2
        y = (WINDOW_HEIGHT - height) // 2

        self.screen.blit(
            img,
            (x, y)
        )

    # =====================================================
    # Draw Text
    # =====================================================

    def draw_text(
        self,
        text,
        font,
        color,
        x,
        y
    ):

        surface = font.render(
            text,
            True,
            color
        )

        self.screen.blit(
            surface,
            (x, y)
        )

    # =====================================================
    # Draw Grid (Debug)
    # =====================================================

    def draw_grid(self):

        if not SHOW_GRID:
            return

        color = (50, 50, 60)

        spacing = 100

        for x in range(
            0,
            WINDOW_WIDTH,
            spacing
        ):

            pygame.draw.line(
                self.screen,
                color,
                (x, 0),
                (x, WINDOW_HEIGHT)
            )

        for y in range(
            0,
            WINDOW_HEIGHT,
            spacing
        ):

            pygame.draw.line(
                self.screen,
                color,
                (0, y),
                (WINDOW_WIDTH, y)
            )