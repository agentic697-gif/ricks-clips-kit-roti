# Chef character cards for ricks-clips-kit roti video.
# Base character = kit gen.chef (tall chef hat, white coat, red neckerchief),
# plus apron, white gloves / red oven mitts, chef shoes, and parametric arm
# poses so the hands really move through every baking action.
import sys, re, os, copy, io, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from PIL import Image
INK = "#2B1F2D"
def SO(sw=12): return f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
L = f'fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round"'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'ch'
os.makedirs(OUT, exist_ok=True)
Z = 1.5
def R(svg, name):
    svg = svg.replace('<g filter="url(#glow)">', '<g>')
    Image.open(io.BytesIO(subprocess.run(['rsvg-convert', '-z', str(Z)], input=svg.encode(), capture_output=True, check=True).stdout)).convert('RGBA').save(f'{OUT}/{name}.png', optimize=True)
HDR = '<svg xmlns="http://www.w3.org/2000/svg" width="740" height="1600" viewBox="0 -120 740 1720">'
SH = f'<ellipse cx="240" cy="682" rx="38" ry="50" fill="{INK}"/>'

def glove(x, y, mitt=False):
    if mitt:
        return (f'<g transform="rotate({-18 if x < 370 else 18} {x} {y})">'
                f'<rect x="{x-30}" y="{y+18}" width="60" height="42" rx="12" fill="#F4E9CF" {SO(9)}/>'
                f'<path d="M{x-42},{y+30} C{x-52},{y-30} {x-20},{y-62} {x+6},{y-58} C{x+38},{y-52} {x+48},{y-6} {x+40},{y+30}Z" fill="#C8322C" {SO(11)}/>'
                f'<path d="M{x-24},{y-30} C{x-6},{y-40} {x+16},{y-38} {x+28},{y-24}" fill="none" stroke="#F4E9CF" stroke-width="8" stroke-linecap="round"/></g>')
    return (f'<circle cx="{x}" cy="{y}" r="43" fill="#FFFFFF" {SO(10)}/>'
            f'<path d="M{x-20},{y-14} q20,-12 40,0 M{x-22},{y+6} q22,-10 44,0" fill="none" stroke="#B9AFC9" stroke-width="6" stroke-linecap="round"/>')

def arm(sx, sy, hx, hy, mitt=False):
    # white chef sleeve with ink outline, elbow bowed outward
    mx, my = (sx + hx) / 2, (sy + hy) / 2
    out = -70 if sx < 370 else 70
    ex, ey = mx + out, my + 55
    p = f'M{sx},{sy} Q{ex:.0f},{ey:.0f} {hx},{hy}'
    return (f'<path d="{p}" {L} stroke-width="66"/>'
            f'<path d="{p}" fill="none" stroke="#FFFFFF" stroke-width="50" stroke-linecap="round"/>'
            f'<path d="{p}" fill="none" stroke="#D6CCE0" stroke-width="12" stroke-linecap="round" opacity="0.7"/>'
            + glove(hx, hy, mitt))

def arms_pose(lh, rh, mitt=False):
    return HDR + SH + arm(232, 660, *lh, mitt) + arm(560, 650, *rh, mitt) + '</svg>'

# pose name -> (left hand xy, right hand xy, oven mitts?)
POSES = {
    'hang': ((118, 1132), (600, 1128), False),
    'hip': ((184, 1006), (562, 1008), False),
    'up': ((70, 474), (698, 484), False),
    'pointR': ((184, 1006), (700, 660), False),
    'pointL': ((40, 660), (562, 1008), False),
    'presentR': ((184, 1006), (645, 555), False),
    'presentL': ((95, 555), (562, 1008), False),
    'hold': ((285, 975), (465, 975), False),
    'holdWide': ((205, 980), (545, 980), False),
    'liftLoaf': ((255, 705), (495, 705), False),
    'thumbs': ((184, 1006), (655, 545), False),
    'wave0': ((184, 1006), (680, 470), False),
    'wave1': ((184, 1006), (715, 520), False),
    'workA': ((280, 945), (470, 945), False),
    'workB': ((255, 905), (495, 975), False),
    'workC': ((300, 975), (450, 905), False),
    # kneading cycle: lift-back -> push -> press-down -> fold
    'knead0': ((265, 855), (485, 855), False),
    'knead1': ((270, 920), (480, 920), False),
    'knead2': ((285, 980), (465, 980), False),
    'knead3': ((320, 930), (430, 930), False),
    # windowpane stretch
    'window0': ((290, 730), (460, 730), False),
    'window1': ((245, 700), (505, 700), False),
    'window2': ((215, 675), (535, 675), False),
    # rounding dough: hands circle around it
    'round0': ((250, 935), (500, 935), False),
    'round1': ((295, 890), (455, 980), False),
    'round2': ((345, 935), (405, 935), False),
    'round3': ((295, 980), (455, 890), False),
    # cloth cover: wide apart, lowering
    'cloth0': ((145, 850), (605, 850), False),
    'cloth1': ((160, 930), (590, 930), False),
    'cloth2': ((185, 985), (565, 985), False),
    # flattening with palms
    'flat0': ((300, 955), (450, 955), False),
    'flat1': ((235, 970), (515, 970), False),
    'flat2': ((175, 980), (575, 980), False),
    # rolling up: hands travel toward the body (up the card)
    'roll0': ((255, 980), (495, 980), False),
    'roll1': ((265, 935), (485, 935), False),
    'roll2': ((275, 890), (475, 890), False),
    'roll3': ((285, 850), (465, 850), False),
    # pouring with right hand, left steadies the bowl
    'pour0': ((285, 970), (555, 795), False),
    'pour1': ((285, 970), (590, 750), False),
    'pour2': ((285, 970), (625, 730), False),
    'sprinkle0': ((184, 1136), (445, 805), False),
    'sprinkle1': ((184, 1136), (500, 790), False),
    'sprinkle2': ((184, 1136), (545, 815), False),
    # cracking an egg: together, then apart
    'crack0': ((330, 875), (420, 875), False),
    'crack1': ((300, 860), (450, 860), False),
    'crack2': ((262, 845), (488, 845), False),
    # mixer knob / speed
    'mix0': ((270, 970), (625, 830), False),
    'mix1': ((270, 970), (645, 875), False),
    'mix2': ((270, 970), (620, 915), False),
    # scraping / dividing / greasing pan
    'scrape0': ((275, 975), (500, 920), False),
    'scrape1': ((275, 975), (545, 960), False),
    'scrape2': ((275, 975), (490, 985), False),
    'grease0': ((240, 975), (430, 930), False),
    'grease1': ((240, 975), (500, 955), False),
    'grease2': ((240, 975), (455, 985), False),
    # oven mitts
    'mittHold': ((200, 985), (550, 985), True),
    'mittReach': ((235, 930), (515, 930), True),
    'mittUp': ((170, 830), (580, 830), True),
    # cutting bread: left holds loaf, right saws
    'cut0': ((275, 975), (505, 895), False),
    'cut1': ((275, 975), (550, 930), False),
    'cut2': ((275, 975), (575, 970), False),
    'cut3': ((275, 975), (530, 980), False),
}

LEGS_RE = r'<path d="M290,1110 C282,1250.*?stroke-width="32"/><path d="M442,1110.*?stroke-width="32"/>'
LEG_PATHS = dict(
    stand=('M290,1110 C282,1250 266,1400 252,1560 l-44,4', 'M442,1110 C464,1200 500,1340 527,1560 l44,4', (196, 1568), (583, 1568)),
    a=('M300,1110 C250,1230 190,1380 150,1540 l-46,-8', 'M440,1110 C500,1220 520,1320 500,1420 C490,1470 520,1520 566,1548 l40,-18', (92, 1536), (618, 1534)),
    b=('M300,1110 C330,1240 330,1340 300,1430 C280,1480 240,1520 190,1540 l-40,-22', 'M440,1110 C500,1230 560,1380 600,1540 l46,-6', (138, 1522), (658, 1538)),
    wide=('M290,1110 C250,1250 200,1400 170,1560 l-46,2', 'M442,1110 C500,1220 560,1380 590,1560 l46,2', (112, 1566), (648, 1566)))
def shoe(x, y):
    return (f'<path d="M{x-64},{y+14} C{x-66},{y-22} {x-30},{y-38} {x+8},{y-34} C{x+48},{y-30} {x+68},{y-8} {x+66},{y+14}Z" fill="#2B1F2D" {SO(9)}/>'
            f'<path d="M{x-64},{y+14} h130" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round"/>')
def legs(kind):
    p1, p2, f1, f2 = LEG_PATHS[kind]
    return HDR + ''.join(f'<path d="{p}" {L} stroke-width="32"/>' for p in (p1, p2)) + shoe(*f1) + shoe(*f2) + '</svg>'
for k in ('stand', 'a', 'b', 'wide'):
    R(legs(k), f'legs_{k}')

def split(svg):
    head = re.search(r'<!--H0-->(.*?)<!--H1-->', svg, re.S).group(1)
    pre = svg[:svg.index('<g filter="url(#glow)">') + len('<g filter="url(#glow)">')]; end = '</g></svg>'
    body = re.sub(r'<!--H0-->.*?<!--H1-->', '', svg, flags=re.S); body = re.sub(r'<!--A0-->.*?<!--A1-->', '', body, flags=re.S)
    body, n = re.subn(r'<ellipse cx="240" cy="682".*?<circle cx="118" cy="1132" r="30" fill="[^"]+"/>', '', body, flags=re.S); assert n == 1
    body, n = re.subn(LEGS_RE, '', body, flags=re.S); assert n == 1
    return body, pre + head + end

chef = copy.deepcopy(gen.chef)
chef['name'] = 'chef'
# apron over the white coat: bib, waist strap, skirt, pocket
apron = (f'<path d="M292,690 L300,1010 L452,1010 L458,690 C410,716 340,716 292,690Z" fill="#C9D4DC" {SO(10)}/>'
         f'<path d="M292,690 L262,628 M458,690 L488,628" stroke="#8FA3B0" stroke-width="20" stroke-linecap="round"/>'
         f'<path d="M205,1010 L545,1010 L565,1265 C450,1295 300,1295 188,1265Z" fill="#B7C7D2" {SO(11)}/>'
         f'<path d="M205,1010 h340" stroke="#7E95A4" stroke-width="16"/>'
         f'<path d="M315,1090 h120 v95 h-120Z" fill="#A5B9C6" {SO(8)}/><path d="M315,1118 h120" stroke="#7E95A4" stroke-width="7"/>'
         f'<path d="M545,1018 C600,1030 625,1075 618,1125 M205,1018 C150,1030 128,1075 136,1125" fill="none" stroke="#8FA3B0" stroke-width="15" stroke-linecap="round"/>')
chef['over'] = chef.get('over', '') + apron
chef['prop'] = ''  # no ladle prop; hands work with 3D props

HN = dict(deadpan={}, blink=dict(blink=True), sus=dict(expr='sus'), smug=dict(expr='smug'),
          shock=dict(expr='shock'), happy=dict(expr='happy'))
sp = dict(chef, pose='none')
body, _ = split(gen.char(sp)); R(body, 'chef_body')
for hn, ov in HN.items():
    c = copy.deepcopy(sp); c.update(ov); R(split(gen.char(c))[1], f'chef_h_{hn}')
for pn, (lh, rh, mitt) in POSES.items():
    R(arms_pose(lh, rh, mitt), f'chef_a_{pn}')
print('chef cards', len(os.listdir(OUT)), sorted(POSES))
