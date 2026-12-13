#!pip install drawsvg
import drawsvg as draw
import random
import math

def draw_letter_a(width=200, height=200, seed=None):
    """ Draws a highly stylized lowercase 'a' composed of an oval-deformed bowl
    and a consistently slanted stem, using quadratic Bezier curves with wider random variations. """
    if seed is not None:
        random.seed(seed)
    d = draw.Drawing(width, height, origin='center')
    # Randomize line thickness with wider limits
    stroke_w = random.uniform(6, 18)
    # Wider randomization for bowl dimensions to allow dramatic oval deformations
    bowl_r_x = random.uniform(-25, -8)     # center horizontal pull
    bowl_h_top = random.uniform(-40, -15)  # top vertical limit
    bowl_h_bot = random.uniform(25, 55)    # bottom vertical limit
    bowl_left = random.uniform(-60, -30)   # left-side extreme point
    # Randomize stem baseline position
    stem_x = random.uniform(10, 25)
    stem_top = random.uniform(-40, -15)
    stem_bot = random.uniform(35, 55)
    # Consistently slant the stem in a single direction (e.g., positive 5 to 20 degrees) to look natural
    slant_angle = random.uniform(5, 20)
    slant_rad = math.radians(slant_angle)
    # Calculate slanted top and bottom X-coordinates for the stem
    # Let the pivot point of slant be at the vertical center (y=0)
    stem_top_x = stem_x + stem_top * math.sin(slant_rad)
    stem_bot_x = stem_x + stem_bot * math.sin(slant_rad)
    a_path = draw.Path(fill='none', stroke='navy', stroke_width=stroke_w,
                       stroke_linecap='round', stroke_linejoin='round')
    # 1. The circular/oval bowl (attaches near the slanted stem line)
    # Start where it meets the stem near the middle (y = 10)
    bowl_start_x = stem_x + 10 * math.sin(slant_rad)
    a_path.M(bowl_start_x - 5, 10) \
          .Q(bowl_start_x - 5, bowl_h_top, bowl_r_x, bowl_h_top) \
          .Q(bowl_left, bowl_h_top, bowl_left, 10) \
          .Q(bowl_left, bowl_h_bot, bowl_r_x, bowl_h_bot) \
          .Q(bowl_start_x - 5, bowl_h_bot, bowl_start_x - 5, 10)
    # 2. The slanted stem on the right
    a_path.M(stem_top_x, stem_top) \
          .L(stem_bot_x, stem_bot)
    d.append(a_path)
    return d

# Generate and display 10 highly deformed random variations of 'a'
for i in range(10):
    print(f"Variation {i+1}:")
    drawing = draw_letter_a()
    display(drawing)
