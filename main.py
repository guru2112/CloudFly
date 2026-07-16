import sys
import pygame

from src.config import *
from src.assets import AssetManager
from src.renderer import Renderer
from src.camera import Camera


def main():

    pygame.init()

    screen = pygame.display.set_mode(WINDOW_SIZE)

    pygame.display.set_caption(WINDOW_TITLE)

    clock = pygame.time.Clock()

    font = pygame.font.SysFont("Consolas", 22)

    # -------------------------------------
    # Engine
    # -------------------------------------

    renderer = Renderer(screen)

    camera = Camera()

    assets = AssetManager()

    assets.load()

    assets.summary()

    running = True

    # -------------------------------------
    # Main Loop
    # -------------------------------------

    while running:

        dt = clock.tick(FPS)

        # -----------------------------
        # Events
        # -----------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

                if event.key == pygame.K_r:
                    camera.reset()

        # -----------------------------
        # Update
        # -----------------------------

        camera.update()

        # -----------------------------
        # Render
        # -----------------------------

        renderer.clear()

        # Sky
        renderer.draw_fill(assets.sky)

        # World Map
        renderer.draw_fit(assets.map)

        # First Hero Cloud
        if len(assets.hero) > 0:

            renderer.draw(
                assets.hero[0],
                camera,
                x=350,
                y=650,
                scale=0.65
            )

        # -----------------------------
        # Debug Grid
        # -----------------------------

        renderer.draw_grid()

        # -----------------------------
        # FPS
        # -----------------------------

        if SHOW_FPS:

            renderer.draw_text(
                f"FPS : {clock.get_fps():.1f}",
                font,
                (255, 255, 255),
                20,
                20
            )

        # -----------------------------
        # Camera Debug
        # -----------------------------

        if SHOW_CAMERA_INFO:

            info = camera.debug_info()

            y = 55

            for line in info:

                renderer.draw_text(
                    line,
                    font,
                    (255, 255, 255),
                    20,
                    y
                )

                y += 28

        pygame.display.flip()

    pygame.quit()

    sys.exit()


if __name__ == "__main__":
    main()