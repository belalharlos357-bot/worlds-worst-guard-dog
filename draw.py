import math
from PIL import Image, ImageDraw

# -----------------------------------------------------------------------------
# CONSTANTS & SETUP (Supersampled to 2048x2048, downscaled to 1024x1024)
# -----------------------------------------------------------------------------
W, H = 2048, 2048

# Colors (Bold, saturated cartoon palette)
BG_WALL = (245, 203, 138)          # Warm cozy yellow-orange wall
CABINET_BG = (184, 115, 51)        # Rich wood brown
CABINET_DARK = (133, 77, 28)       # Dark wood accent
COUNTER_TOP = (222, 216, 207)      # Marble/tile light gray-cream
COUNTER_BODY = (87, 130, 117)      # Retro teal counter base
COUNTER_SHADOW = (60, 94, 84)      # Darker teal for counter depth
WINDOW_NIGHT = (30, 45, 75)        # Deep night blue
MOON_COLOR = (255, 253, 208)       # Soft warm moon
FRAME_COLOR = (28, 28, 28)         # Bold black outlines

# Dog colors (Golden retriever)
DOG_MAIN = (242, 169, 75)
DOG_SHADOW = (214, 131, 40)
DOG_EAR = (214, 131, 40)
DOG_TONGUE = (255, 107, 135)
DOG_MOUTH = (120, 20, 20)
DOG_COLLAR = (48, 120, 219)        # Simple blue guard collar band
DOG_BELLY = (255, 225, 175)        # Cream belly patch

# Raccoon colors
RAC_GRAY = (112, 117, 128)
RAC_DARK = (64, 69, 77)
RAC_WHITE = (240, 242, 245)
RAC_MASK = (45, 48, 54)
RAC_NOSE = (25, 28, 33)

# Food & Props
COOKIE_DOUGH = (219, 172, 105)
CHOCO_CHIP = (74, 45, 28)
JAR_GLASS = (210, 235, 240, 180)  # translucent-ish effect via color mix
JAR_LID = (235, 235, 235)
MILK_WHITE = (255, 255, 255)
SAUSAGE_RED = (189, 45, 53)
CHEESE_YELLOW = (255, 204, 51)
SPARKLE_YELLOW = (255, 225, 77)
HEART_PINK = (255, 77, 136)

# -----------------------------------------------------------------------------
# HELPER FUNCTIONS
# -----------------------------------------------------------------------------
def draw_poly_outline(draw, points, fill_color, outline_color=FRAME_COLOR, width=10):
    """Draws a polygon with a thick cartoon outline."""
    if fill_color:
        draw.polygon(points, fill=fill_color)
    if outline_color and width > 0:
        draw.polygon(points, outline=outline_color, width=width)

def draw_ellipse_outline(draw, box, fill_color, outline_color=FRAME_COLOR, width=10):
    """Draws an ellipse with a thick cartoon outline."""
    if fill_color:
        draw.ellipse(box, fill=fill_color)
    if outline_color and width > 0:
        draw.ellipse(box, outline=outline_color, width=width)

def draw_arc_line(draw, xy, start, end, fill_color=FRAME_COLOR, width=10):
    """Draws a thick arc/line for motion lines or eyebrows."""
    draw.arc(xy, start=start, end=end, fill=fill_color, width=width)

def draw_curved_path(draw, points, fill_color=None, outline_color=FRAME_COLOR, width=10):
    """Draws a smooth thick line or filled shape through points using pie/lines."""
    if len(points) < 2:
        return
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill=outline_color, width=width)
    if fill_color and len(points) > 2:
        draw.polygon(points, fill=fill_color, outline=outline_color)

def draw_sparkle(draw, x, y, size, color):
    """Draws a cute cartoon star sparkle."""
    pts = [
        (x, y - size), (x + size//3, y - size//3), (x + size, y),
        (x + size//3, y + size//3), (x, y + size), (x - size//3, y + size//3),
        (x - size, y), (x - size//3, y - size//3)
    ]
    draw_poly_outline(draw, pts, color, FRAME_COLOR, width=6)

def draw_heart(draw, x, y, size, color):
    """Draws a cozy cartoon heart."""
    box = [x - size, y - size, x + size, y + size]
    draw.ellipse([x - size, y - size, x, y + size//2], fill=color, outline=FRAME_COLOR, width=6)
    draw.ellipse([x, y - size, x + size, y + size//2], fill=color, outline=FRAME_COLOR, width=6)
    pts = [(x - size + 2, y), (x + size - 2, y), (x, y + size + size//2)]
    draw.polygon(pts, fill=color, outline=FRAME_COLOR)

# -----------------------------------------------------------------------------
# IMAGE INITIALIZATION
# -----------------------------------------------------------------------------
base_img = Image.new("RGBA", (W, H), BG_WALL)
draw = ImageDraw.Draw(base_img)

# -----------------------------------------------------------------------------
# 1. BACKGROUND & ENVIRONMENT (Walls, Window, Cabinets)
# -----------------------------------------------------------------------------

# Vertical wall paneling lines for cozy kitchen texture
for x_pos in range(0, W, 250):
    draw.line([(x_pos, 0), (x_pos, 1350)], fill=(225, 183, 118), width=6)

# Upper Cabinets (Top Left & Top Right)
# Left Cabinet
draw.rectangle([0, 0, 700, 350], fill=CABINET_BG, outline=FRAME_COLOR, width=10)
draw.rectangle([40, 40, 660, 310], fill=None, outline=CABINET_DARK, width=8)
draw.rectangle([340, 40, 350, 310], fill=CABINET_DARK) # Cabinet divider
# Right Cabinet
draw.rectangle([1350, 0, 2048, 350], fill=CABINET_BG, outline=FRAME_COLOR, width=10)
draw.rectangle([1390, 40, 2008, 310], fill=None, outline=CABINET_DARK, width=8)

# Center Window with Night View & Moon
win_box = [750, 60, 1300, 600]
# Window frame outer
draw.rectangle([730, 40, 1320, 620], fill=CABINET_BG, outline=FRAME_COLOR, width=10)
# Window glass (Night sky)
draw.rectangle(win_box, fill=WINDOW_NIGHT, outline=FRAME_COLOR, width=10)
# Moon
draw.ellipse([980, 140, 1120, 280], fill=MOON_COLOR, outline=FRAME_COLOR, width=8)
# Window panes cross
draw.line([(1025, 60), (1025, 600)], fill=FRAME_COLOR, width=10)
inner_y_line = [750, 330, 1300, 330]
draw.line(inner_y_line, fill=FRAME_COLOR, width=10)

# Window sill
draw.rectangle([710, 600, 1340, 640], fill=CABINET_DARK, outline=FRAME_COLOR, width=10)

# -----------------------------------------------------------------------------
# 2. KITCHEN COUNTER (Lower third)
# -----------------------------------------------------------------------------
counter_y = 1350
# Counter Top (Thick slab)
draw.rectangle([0, counter_y, W, counter_y + 100], fill=COUNTER_TOP, outline=FRAME_COLOR, width=10)
# Counter Body
draw.rectangle([0, counter_y + 100, W, H], fill=COUNTER_BODY, outline=FRAME_COLOR, width=10)
# Counter Details (Cabinets below with doors, drawers, and round knobs)
# Left cabinet unit
draw.rectangle([150, counter_y + 150, 900, H - 50], fill=COUNTER_SHADOW, outline=FRAME_COLOR, width=8)
# Left upper drawers
draw.rectangle([180, counter_y + 180, 500, counter_y + 350], fill=COUNTER_BODY, outline=FRAME_COLOR, width=6)
draw.ellipse([330, counter_y + 250, 350, counter_y + 270], fill=FRAME_COLOR)
draw.rectangle([530, counter_y + 180, 870, counter_y + 350], fill=COUNTER_BODY, outline=FRAME_COLOR, width=6)
draw.ellipse([690, counter_y + 250, 710, counter_y + 270], fill=FRAME_COLOR)
# Left lower cabinet doors
draw.rectangle([180, counter_y + 380, 500, H - 80], fill=COUNTER_BODY, outline=FRAME_COLOR, width=6)
draw.ellipse([460, counter_y + 550, 480, counter_y + 570], fill=FRAME_COLOR)
draw.rectangle([530, counter_y + 380, 870, H - 80], fill=COUNTER_BODY, outline=FRAME_COLOR, width=6)
draw.ellipse([550, counter_y + 550, 570, counter_y + 570], fill=FRAME_COLOR)

# Right cabinet unit
draw.rectangle([1150, counter_y + 150, 1900, H - 50], fill=COUNTER_SHADOW, outline=FRAME_COLOR, width=8)
draw.rectangle([1180, counter_y + 180, 1500, H - 80], fill=COUNTER_BODY, outline=FRAME_COLOR, width=6)
draw.ellipse([1460, counter_y + 550, 1480, counter_y + 570], fill=FRAME_COLOR)
draw.rectangle([1530, counter_y + 180, 1850, H - 80], fill=COUNTER_BODY, outline=FRAME_COLOR, width=6)
draw.ellipse([1550, counter_y + 550, 1570, counter_y + 570], fill=FRAME_COLOR)

# -----------------------------------------------------------------------------
# 3. DOG (Huge, overly friendly, holding cookie jar lid & offering cookies)
# -----------------------------------------------------------------------------

# Dog body (standing on hind legs from floor to mid-counter)
dog_body_poly = [
    (150, 2048), (150, 1200), (300, 1000), (600, 950), 
    (750, 1000), (850, 1200), (850, 2048)
]
draw_poly_outline(draw, dog_body_poly, DOG_MAIN, FRAME_COLOR, width=12)

# Dog Cream Belly Patch & Hind Feet
draw.ellipse([300, 1300, 700, 1950], fill=DOG_BELLY, outline=FRAME_COLOR, width=8)
# Hind feet paws at bottom
draw.ellipse([120, 1900, 320, 2048], fill=DOG_MAIN, outline=FRAME_COLOR, width=10)
draw.ellipse([680, 1900, 880, 2048], fill=DOG_MAIN, outline=FRAME_COLOR, width=10)

# Dog fluffy chest fur tufts
for cx, cy in [(250, 1100), (320, 1050), (400, 1020), (500, 1020), (600, 1050)]:
    draw_ellipse_outline(draw, [cx, cy, cx+120, cy+120], DOG_MAIN, FRAME_COLOR, width=8)

# Dog Left Arm / Paw holding cookie jar lid well above face
left_arm_poly = [
    (300, 950), (180, 720), (220, 480), (380, 480), (420, 750)
]
draw_poly_outline(draw, left_arm_poly, DOG_MAIN, FRAME_COLOR, width=10)

# Dog Right Arm / Paw offering cookies towards raccoon/center
right_arm_poly = [
    (650, 950), (800, 900), (950, 980), (900, 1080), (700, 1050)
]
draw_poly_outline(draw, right_arm_poly, DOG_MAIN, FRAME_COLOR, width=10)

# Dog Big Floppy Ears
# Left Ear
draw.polygon([(250, 500), (120, 700), (200, 850), (320, 700)], fill=DOG_EAR, outline=FRAME_COLOR, width=10)
# Right Ear
draw.polygon([(650, 480), (780, 680), (720, 830), (580, 680)], fill=DOG_EAR, outline=FRAME_COLOR, width=10)

# Dog Head (Huge round shape, left-center)
head_box = [200, 400, 750, 900]
draw_ellipse_outline(draw, head_box, DOG_MAIN, FRAME_COLOR, width=12)

# Muzzle / Snout area (lighter cream tone)
muzzle_box = [350, 600, 600, 820]
draw_ellipse_outline(draw, muzzle_box, (255, 225, 175), FRAME_COLOR, width=10)

# Big Happy Dopey Eyes (Happy closed curves / arches)
# Left Eye
draw.arc([300, 520, 440, 660], start=0, end=180, fill=FRAME_COLOR, width=12)
# Right Eye
draw.arc([510, 520, 650, 660], start=0, end=180, fill=FRAME_COLOR, width=12)

# Cute Dog Nose
draw.polygon([(440, 650), (510, 650), (475, 700)], fill=FRAME_COLOR)

# Huge Grin & Tongue Out
draw.arc([380, 640, 570, 780], start=0, end=180, fill=FRAME_COLOR, width=10)
# Tongue hanging out delightfully
tongue_box = [435, 730, 515, 850]
draw_ellipse_outline(draw, tongue_box, DOG_TONGUE, FRAME_COLOR, width=10)
# Tongue center line
draw.line([(475, 750), (475, 830)], fill=(220, 70, 95), width=6)

# Dog Simple Curved Blue Collar Band (No spikes)
collar_pts = [
    (320, 860), (630, 860), (620, 910), (330, 910)
]
draw_curved_path(draw, collar_pts, fill_color=DOG_COLLAR, outline_color=FRAME_COLOR, width=10)

# Little Guard Cap perched on top of head
draw.polygon([(400, 420), (550, 420), (580, 480), (370, 480)], fill=(50, 70, 110), outline=FRAME_COLOR, width=10)
draw.rectangle([340, 470, 580, 500], fill=(50, 70, 110), outline=FRAME_COLOR, width=10)
# Cap visor
draw.arc([330, 480, 590, 530], start=0, end=180, fill=FRAME_COLOR, width=10)

# Tail wagging motion arcs (behind dog left side)
for arc_r in [120, 160, 200]:
    draw_arc_line(draw, [40 - arc_r//2, 1100 - arc_r//2, 40 + arc_r//2, 1100 + arc_r//2], start=270, end=450, fill_color=(210, 140, 50), width=10)

# -----------------------------------------------------------------------------
# 4. COOKIE JAR & LID (Being held open by dog's paw)
# -----------------------------------------------------------------------------
# Big Cookie Jar Base (Sitting on counter near center-left)
jar_x, jar_y = 650, 950
# Jar body
draw.ellipse([jar_x, jar_y, jar_x + 300, jar_y + 400], fill=(230, 245, 250), outline=FRAME_COLOR, width=10)
# Jar rim
draw.ellipse([jar_x - 10, jar_y - 10, jar_x + 310, jar_y + 50], fill=(210, 230, 235), outline=FRAME_COLOR, width=10)

# Lifted Cookie Jar Lid (Held in air safely away by dog's left paw)
lid_box = [180, 380, 380, 460]
draw_ellipse_outline(draw, lid_box, JAR_LID, FRAME_COLOR, width=10)
# Lid handle
draw.ellipse([260, 340, 300, 390], fill=JAR_LID, outline=FRAME_COLOR, width=8)

# -----------------------------------------------------------------------------
# 5. THE OFFERED COOKIES (Being offered to raccoon)
# -----------------------------------------------------------------------------
# A stack of golden cookies sitting right on the dog's open right paw / palm area
for cx_off, cy_off in [(820, 950), (870, 920), (840, 890), (900, 950)]:
    # Cookie base
    draw.ellipse([cx_off, cy_off, cx_off + 90, cy_off + 50], fill=COOKIE_DOUGH, outline=FRAME_COLOR, width=8)
    # Chocolate chips
    for chip_dx, chip_dy in [(20, 15), (50, 20), (35, 30)]:
        draw.ellipse([cx_off + chip_dx, cy_off + chip_dy, cx_off + chip_dx + 12, cy_off + chip_dy + 12], fill=CHOCO_CHIP)

# -----------------------------------------------------------------------------
# 6. RACCOON INTRUDER (Tiny, smug, cheeks stuffed, full of loot on counter right)
# -----------------------------------------------------------------------------

# Raccoon Curved Striped Tail (curling up behind on right, attached to body)
tail_pts = [(1480, 1350), (1600, 1450), (1750, 1350), (1820, 1150), (1750, 950)]
draw_curved_path(draw, tail_pts, fill_color=RAC_GRAY, outline_color=FRAME_COLOR, width=14)
# Tail alternating gray and dark stripes
for tx, ty in [(1620, 1400), (1740, 1250), (1790, 1050)]:
    draw.ellipse([tx-25, ty-25, tx+25, ty+25], fill=RAC_DARK, outline=FRAME_COLOR, width=6)

# Raccoon Body (standing on counter right)
rac_body_box = [1300, 1100, 1700, 1400]
draw_ellipse_outline(draw, rac_body_box, RAC_GRAY, FRAME_COLOR, width=12)

# Raccoon Belly (lighter gray)
draw.ellipse([1400, 1180, 1620, 1380], fill=RAC_WHITE, outline=FRAME_COLOR, width=8)

# Raccoon Stuffed Cheeks & Head
rac_head_box = [1350, 900, 1720, 1200]
draw_ellipse_outline(draw, rac_head_box, RAC_GRAY, FRAME_COLOR, width=12)

# Massive Stuffed Cheeks (full of cookies!)
draw.ellipse([1320, 1020, 1500, 1181], fill=RAC_WHITE, outline=FRAME_COLOR, width=10)
draw.ellipse([1570, 1020, 1750, 1181], fill=RAC_WHITE, outline=FRAME_COLOR, width=10)

# Raccoon Attached Ears
# Left Ear (attached securely to head)
draw.polygon([(1380, 930), (1330, 800), (1460, 890)], fill=RAC_GRAY, outline=FRAME_COLOR, width=10)
draw.polygon([(1370, 910), (1345, 830), (1430, 880)], fill=RAC_WHITE)
# Right Ear (attached securely to head)
draw.polygon([(1640, 930), (1690, 800), (1560, 890)], fill=RAC_GRAY, outline=FRAME_COLOR, width=10)
draw.polygon([(1650, 910), (1675, 830), (1590, 880)], fill=RAC_WHITE)

# Raccoon Eye Mask (Classic bandit mask)
mask_poly = [
    (1380, 970), (1520, 970), (1550, 1020), (1670, 970), 
    (1700, 1050), (1600, 1100), (1520, 1050), (1440, 1100), (1350, 1050)
]
draw_poly_outline(draw, mask_poly, RAC_MASK, FRAME_COLOR, width=8)

# Smug Half-lidded Eyes (Slanted lines under mask)
# Left eye smug squint
draw.line([(1410, 1010), (1480, 1030)], fill=RAC_WHITE, width=8)
draw.ellipse([1430, 1015, 1450, 1035], fill=FRAME_COLOR)
# Right eye smug squint
draw.line([(1570, 1030), (1640, 1010)], fill=RAC_WHITE, width=8)
draw.ellipse([1590, 1015, 1610, 1035], fill=FRAME_COLOR)

# Raccoon Tiny Smirk, Nose & Cookie sticking out of mouth
draw.ellipse([1510, 1060, 1540, 1090], fill=RAC_NOSE)
# Cookie sticking out of mouth
draw.ellipse([1495, 1080, 1555, 1120], fill=COOKIE_DOUGH, outline=FRAME_COLOR, width=6)
draw.ellipse([1515, 1095, 1525, 1105], fill=CHOCO_CHIP)
draw.ellipse([1535, 1090, 1545, 1100], fill=CHOCO_CHIP)

# Raccoon Arms hugging a small stack of cookies
rac_left_arm = [(1380, 1180), (1430, 1260), (1490, 1220), (1440, 1160)]
draw_poly_outline(draw, rac_left_arm, RAC_GRAY, FRAME_COLOR, width=8)
rac_right_arm = [(1690, 1180), (1640, 1260), (1580, 1220), (1630, 1160)]
draw_poly_outline(draw, rac_right_arm, RAC_GRAY, FRAME_COLOR, width=8)

# Small stack of cookies hugged in arms
for sc_dy in [0, -18, -36]:
    sc_y = 1200 + sc_dy
    draw.ellipse([1450, sc_y, 1620, sc_y + 35], fill=COOKIE_DOUGH, outline=FRAME_COLOR, width=6)
    draw.ellipse([1500, sc_y + 10, 1512, sc_y + 22], fill=CHOCO_CHIP)
    draw.ellipse([1560, sc_y + 8, 1572, sc_y + 20], fill=CHOCO_CHIP)

# -----------------------------------------------------------------------------
# 7. LOOT PILE ON COUNTER (Cookies, Sausage Chain, Cheese Wedge, Milk Bottle)
# -----------------------------------------------------------------------------

# Toppled Milk Bottle (spilling delicious milk)
milk_bottle_poly = [
    (980, 1300), (1150, 1280), (1180, 1340), (1000, 1360)
]
draw_poly_outline(draw, milk_bottle_poly, MILK_WHITE, FRAME_COLOR, width=8)
# Bottle neck & cap
draw.rectangle([1150, 1295, 1210, 1325], fill=(200, 220, 230), outline=FRAME_COLOR, width=8)
# Spilled Milk puddle on counter
draw.ellipse([1150, 1330, 1400, 1360], fill=MILK_WHITE, outline=FRAME_COLOR, width=8)

# Sausage Link Chain (festive burglar loot draped over counter)
sausage_pts = [(1100, 1330), (1200, 1355), (1300, 1330), (1400, 1355), (1500, 1330)]
for sx, sy in sausage_pts[:-1]:
    draw.ellipse([sx, sy, sx + 60, sy + 45], fill=SAUSAGE_RED, outline=FRAME_COLOR, width=8)
# connecting twine
for i in range(len(sausage_pts)-1):
    p1 = sausage_pts[i]
    p2 = sausage_pts[i+1]
    draw.line([p1, p2], fill=(80, 40, 20), width=6)

# Triangle Cheese Wedge
cheese_poly = [(1650, 1300), (1780, 1280), (1720, 1350)]
draw_poly_outline(draw, cheese_poly, CHEESE_YELLOW, FRAME_COLOR, width=8)
# Cheese holes
for hx, hy in [(1680, 1310), (1730, 1315), (1700, 1335)]:
    draw.ellipse([hx, hy, hx+12, hy+12], fill=(210, 150, 20), outline=FRAME_COLOR, width=4)

# Scattered Cookies on Counter Foreground
for cx, cy in [(950, 1340), (1050, 1350), (1580, 1340), (1800, 1330)]:
    draw.ellipse([cx, cy, cx+70, cy+40], fill=COOKIE_DOUGH, outline=FRAME_COLOR, width=8)
    for c_dx, c_dy in [(20, 10), (40, 20)]:
        draw.ellipse([cx + c_dx, cy + c_dy, cx + c_dx + 10, cy + c_dy + 10], fill=CHOCO_CHIP)

# Cookie Crumbs Flying in Air (Comedy action)
crumb_positions = [
    (550, 850), (600, 800), (520, 780), (700, 880), 
    (1250, 1000), (1300, 950), (1200, 920), (1380, 980)
]
for crx, cry in crumb_positions:
    draw.ellipse([crx, cry, crx+16, cry+16], fill=COOKIE_DOUGH, outline=FRAME_COLOR, width=4)
    # Tiny crumb specs
    draw.ellipse([crx+20, cry+10, crx+26, cry+16], fill=CHOCO_CHIP)

# -----------------------------------------------------------------------------
# 8. ADORATION & COMEDY EXTRAS (Hearts, Sparkles around dog's happy head)
# -----------------------------------------------------------------------------

# Sparkles and Hearts floating around the happy dog
draw_sparkle(draw, 220, 350, 40, SPARKLE_YELLOW)
draw_sparkle(draw, 680, 380, 50, SPARKLE_YELLOW)
draw_heart(draw, 180, 480, 35, HEART_PINK)
draw_heart(draw, 720, 460, 45, HEART_PINK)
draw_sparkle(draw, 450, 320, 30, SPARKLE_YELLOW)

# Motion lines for dog's tail / body enthusiasm
for mx, my, mr in [(100, 1150, 40), (80, 1250, 30), (120, 1050, 35)]:
    draw.arc([mx-mr, my-mr, mx+mr, my+mr], start=120, end=240, fill=FRAME_COLOR, width=8)

# -----------------------------------------------------------------------------
# DOWNSCALE & SAVE (Supersampling 2048x2048 -> 1024x1024 with LANCZOS)
# -----------------------------------------------------------------------------
final_img = base_img.resize((1024, 1024), Image.Resampling.LANCZOS)
final_img.convert("RGB").save("entry.png", "PNG")
