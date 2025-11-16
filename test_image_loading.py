#!/usr/bin/env python3
"""Test script to verify pygame image loading works"""
import sys
import os

# Ensure we're using the local reconchess package
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Test the image loading without opening a full window
def test_image_loading():
    from importlib.resources import files
    import tempfile
    import contextlib

    # Block pygame output
    with contextlib.redirect_stdout(None):
        import pygame

    # Initialize pygame
    pygame.init()

    # Create a minimal display (required for macOS)
    screen = pygame.display.set_mode((100, 100))

    print("Testing image loading...")

    # Try to load one image
    img_path = 'res/white/K.png'
    resource_path = files('reconchess').joinpath(img_path)

    # Write resource to temporary file
    img_data = resource_path.read_bytes()
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
        tmp_file.write(img_data)
        tmp_path = tmp_file.name

    try:
        img = pygame.image.load(tmp_path)
        print(f"✓ Successfully loaded {img_path}")
        print(f"  Image size: {img.get_size()}")
        print(f"  Image format: {img.get_bitsize()} bit")
        success = True
    except Exception as e:
        print(f"✗ Failed to load {img_path}: {e}")
        success = False
    finally:
        os.unlink(tmp_path)

    pygame.quit()
    return success

if __name__ == '__main__':
    success = test_image_loading()
    sys.exit(0 if success else 1)
