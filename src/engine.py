"""
=========================================================
CloudFly Engine
Main Engine
=========================================================
"""

import sys
import pygame

from .config import *
from .assets import AssetManager
from .renderer import Renderer
from .camera import Camera
from .scene import Scene


class Engine:

    def __init__(self):

        pygame.init()

        # --------------------------------------------
        # Window
        # --------------------------------------------

        self.screen = pygame.display.set_mode(WINDOW_SIZE)

        pygame.display.set_caption(WINDOW_TITLE)

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("Consolas", 22)

        # --------------------------------------------
        # Core Systems
        # --------------------------------------------

        self.assets = AssetManager()
        self.assets.load()
        self.assets.summary()

        self.camera = Camera()

        self.renderer = Renderer(self.screen)

        # --------------------------------------------
        # Scene
        # --------------------------------------------

        self.scene = Scene(
            assets=self.assets,
            camera=self.camera,
            renderer=self.renderer,
            font=self.font,
            clock=self.clock
        )

        self.running = True

    # =====================================================
    # Event Handling
    # =====================================================

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.running = False

                if event.key == pygame.K_r:
                    self.camera.reset()

    # =====================================================
    # Update
    # =====================================================

    def update(self, dt):

        self.camera.update()

        self.scene.update(dt)

    # =====================================================
    # Render
    # =====================================================

    def render(self):

        self.renderer.clear()

        self.scene.render()

        pygame.display.flip()

    # =====================================================
    # Main Loop
    # =====================================================

    def run(self):

        while self.running:

            dt = self.clock.tick(FPS) / 1000.0

            self.handle_events()

            self.update(dt)

            self.render()

        pygame.quit()

        sys.exit()