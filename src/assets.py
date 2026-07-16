"""
=========================================================
CloudFly Engine
Asset Manager
=========================================================
"""

from pathlib import Path
import pygame

from .config import *


class AssetManager:

    def __init__(self):

        # Cloud Categories
        self.hero = []
        self.side = []
        self.bottom = []
        self.ceiling = []
        self.wispy = []

        # Single Images
        self.sky = None
        self.map = None

        self.total_assets = 0

    # =====================================================
    # Public Loader
    # =====================================================

    def load(self):

        print("\n========================================")
        print("Loading CloudFly Assets...")
        print("========================================")

        self.hero = self._load_folder(HERO_DIR, "Hero")
        self.side = self._load_folder(SIDE_DIR, "Side")
        self.bottom = self._load_folder(BOTTOM_DIR, "Bottom")
        self.ceiling = self._load_folder(CEILING_DIR, "Ceiling")
        self.wispy = self._load_folder(WISPY_DIR, "Wispy")

        self.sky = self._load_single(SKY_DIR, "Sky")
        self.map = self._load_single(MAP_DIR, "World Map")

        print("========================================")
        print(f"Total Assets Loaded : {self.total_assets}")
        print("========================================\n")

    # =====================================================
    # Load Folder
    # =====================================================

    def _load_folder(self, folder: Path, label: str):

        images = []

        if not folder.exists():
            print(f"[Missing Folder] {folder}")
            return images

        files = self._scan_images(folder)

        for file in files:

            try:

                image = pygame.image.load(str(file)).convert_alpha()

                images.append(image)

                self.total_assets += 1

                print(f"[OK] {label:<12} {file.name}")

            except Exception as e:

                print(f"[FAILED] {file.name}")
                print(e)

        return images

    # =====================================================
    # Load Single Image
    # =====================================================

    def _load_single(self, folder: Path, label: str):

        if not folder.exists():
            raise FileNotFoundError(folder)

        files = self._scan_images(folder)

        if len(files) == 0:
            raise FileNotFoundError(folder)

        file = files[0]

        image = pygame.image.load(str(file)).convert_alpha()

        self.total_assets += 1

        print(f"[OK] {label:<12} {file.name}")

        return image

    # =====================================================
    # Scan Images
    # =====================================================

    def _scan_images(self, folder: Path):

        files = []

        for file in folder.iterdir():

            if not file.is_file():
                continue

            if file.suffix.lower() in SUPPORTED_IMAGE_FORMATS:
                files.append(file)

        files.sort()

        return files

    # =====================================================
    # Summary
    # =====================================================

    def summary(self):

        print("\n========== Asset Summary ==========\n")

        print(f"Hero Clouds     : {len(self.hero)}")
        print(f"Side Clouds     : {len(self.side)}")
        print(f"Bottom Clouds   : {len(self.bottom)}")
        print(f"Ceiling Clouds  : {len(self.ceiling)}")
        print(f"Wispy Clouds    : {len(self.wispy)}")

        print()

        print(f"Sky Loaded      : {'Yes' if self.sky else 'No'}")
        print(f"Map Loaded      : {'Yes' if self.map else 'No'}")

        print("\n===================================\n")