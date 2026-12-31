# Court Flap: Tennis Themed Flappy Bird (Pygame)
A custom tennis-themed game built from scratch in Python and Pygame for my IB Middle Years Programme (MYP Personal Project). Players navigate a winged tennis ball through a series of tennis ball cans. Featuring hand drawn sprites, tuned physics, and a modular architecture.

Project Overview:

Inspiration: As a high school tennis player and beginner game developer I wanted to challenge myself by creating a tennis themed game using Python and Pygame.
Learning Goal: Learn to utilize pygame functions to cr eating a working 2D game.
Product Goal: A custom tennis themed flappy bird game, with custom sprites and physics.

Key Technical Features:

1. Pixel-Perfect Mask Collisions - Uses pygame.mask.from_surface instead of basic rectangular hitboxes so all collisions are matched exactly to the sprite.
2. Frame-Rate Independent Physics - Locked at 60 SPS with tuned gravity acceleration, flap impulse velocity, and clamped obstacle gap generation.
3. High Score Storage - Automatically saves and loads local high scores using JSON.

How to Run Locally:

1. Clone the repository - git clone https://github.com/dcamib-00/Tennis-Themed-Flappy-Bird-Clone.git
                          cd Tennis-Themed-Flappy-Bird-Clone
3. Install dependencies - pip install -r requirements.txt
4. Launch the game - python __main__.py

Controls:
SPACE - Flap wings upward / restart game

Camila P @dcamib-00
High School Student Developer, Class of 2029 | IB MYP Personal Project
