"""The town that children run: cast, locations and props. Run: npm run kidtown:textures, then npm run kidtown:model"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parts; from kidtown_cast import *
parts.SHING = SHING = lambda: mat('ShinglesRed', tex='shingles_red', rough=.9, bump=.6)
parts.WOOD = WOOD = lambda: mat('Oak', tex='oak', rough=.55, bump=.5)
WHITE = lambda: flat('White', 'fbfaf6', .6); GOLDM = lambda: flat('GoldM', 'ffcb45', .28, .55); RED = lambda: flat('RedM', 'e63c3c', .45); BLUE = lambda: flat('BlueM', '2f6fe0', .45); YELL = lambda: flat('YellowM', 'ffcf2e', .45); SKYG = lambda: mat('View_Sky', 'bfe8ff', rough=1, glow=1)
def pic(n, tex, c, w, h, face='z', parent=None, back=None, th=.08, glow=0):
    """A printed panel: a thin board with the picture on its front."""
    o = plane(n, mat('Pic_' + tex, tex=tex, rough=.85), (c[0], c[1], c[2] + (th / 2 + .006 if face == 'z' else 0)), w, h, face, None, parent)
    if face == 'z': box(n + 'B', back or WHITE(), c, (w + .04, h + .04, th), .02, 1, parent)
    return o
def room(wallm, floor, x, zb, zf, y, tile=8, front=True):
    plane('Floor', floor, (0, 0, (zb + zf) / 2), 2 * x, zf - zb, 'y', tile); wall(wallm, 'z', zb, -x, x, 0, y); wall(wallm, 'l', -x, zb, zf, 0, y); wall(wallm, 'r', x, zb, zf, 0, y); plane('Ceil', mat('Wall_Ceil', 'fff6e6', rough=.95), (0, y, (zb + zf) / 2), 2 * x, zf - zb, 'y'); skirt(-x, x, zb, zf)
def window(x, y, z, w, h): box('Pane', SKYG(), (x, y, z - .04), (w, h, .05), 0); frame(x, y, z + .06, w, h)
def bench(x, y, z, w, ry=0): e = empty('Bn', P(x, y, z), None, ry); box('BnS', WOOD(), (0, 1.35, 0), (w, .2, 1.3), .05, 4, e); box('BnB', WOOD(), (0, 2.5, -.6), (w, 1.5, .16), .05, 4, e); [box('BnL', WOOD(), (s * (w / 2 - .2), .68, 0), (.24, 1.36, 1.1), .04, 4, e) for s in (1, -1)]

# ---------- the main street: candy houses, flags, a town hall at the end ----------
begin()
plane('Lawn', GROUND('grass'), (0, 0, -15), 120, 100, 'y', 9); plane('Road', GROUND('asphalt'), (0, .03, -6), 9, 70, 'y', 7); plane('Square', GROUND('cobble'), (0, .05, -34), 30, 16, 'y', 7)
for s in (1, -1): box('Pave', mat('ConcreteB', tex='concrete', rough=.9), (s * 5.9, .1, -4), (2.8, .24, 56), .05, 5); box('Kerb', IVORY(), (s * 4.55, .1, -4), (.2, .26, 56), .04, 5)
for i in range(14): box('Dash', flat('RoadLine', 'fff0b8'), (0, .05, 20 - i * 4), (.24, .02, 2.2), 0)
for i in range(7): box('Zebra', WHITE(), (-3.6 + i * 1.2, .05, -12), (.62, .02, 3), 0)
for s, z, c, dr in [(-1, 6, 'pink', '2f8fa0'), (1, 4, 'sun', 'd2483c'), (-1, -5.5, 'sky', 'f08a2c'), (1, -7.5, 'mint', 'a04ab0'), (-1, -17, 'sun', '3a7ad0'), (1, -19, 'pink', '2f9a60'), (-1, 17.5, 'mint', 'd2483c'), (1, 15.5, 'sky', 'f08a2c')]: house(s * 12.4, z, -s * 90, c, 9, 7, door=dr)
for x, z in ((-8.4, 10.5), (-8.5, .2), (8.6, -1.6), (8.4, 9.4), (-8.5, -11.4), (8.5, -13.2)): bush(x, z, 1.1)
FL = ('ff6a8a', 'ffd23c', 'ffffff', 'ff8f3c')
for i in range(46):
    s = 1 if i % 2 else -1; x, z = s * rnd.uniform(7.7, 9.1), rnd.uniform(-24, 14); rod('Stem', flat('Stem', '4c9a48'), (x, 0, z), (x, .5, z), .04, None, 5); ball('Flw', flat('Flw' + FL[i % 4], FL[i % 4]), (x, .58, z), .19, None, (1, .6, 1), 1)
tree(-10.5, -.4, .8); tree(11, -1.9, .85); tree(-17, -30, 1.3); tree(17, -31, 1.4); tree(-10.8, -23.5, 1); tree(10.8, -25, 1)
for z, y in ((3, 9.4), (-7, 9.6), (-17, 9.8)):                                                    # flags across the street
    for s in (1, -1): rod('FPole', WHITE(), (s * 6.9, 0, z), (s * 6.9, y + .6, z), .1, None); ball('FTop', GOLDM(), (s * 6.9, y + .7, z), .22, None, sub=2)
    pt = lambda u: (-6.9 + 13.8 * u, y + .3 - 1.5 * 4 * u * (1 - u), z)
    for i in range(18):
        a, b = pt(i / 18), pt((i + 1) / 18); rod('FRope', WHITE(), a, b, .03, None, 5); c = ('ff5a5a', 'ffd23c', '3aa0f0', '4ccf7a', 'ff8fc8')[i % 5]
        me = bpy.data.meshes.new('Flag'); mx = (a[0] + b[0]) / 2; me.from_pydata([P(a[0] + .06, a[1], z), P(b[0] - .06, b[1], z), P(mx, (a[1] + b[1]) / 2 - .95, z + .12)], [], [(0, 2, 1), (0, 1, 2)]); link('Flag', me, flat('Flag' + c, c), None, None, 0)
TH = siding('sun'); box('Hall', TH, (0, 6, -42), (22, 12, 8), .05, 6); gable('HallR', 0, 12, -42, 22, 8, 4, TH); box('HPlinth', IVORY(), (0, .6, -36.4), (13, 1.2, 4), .05); [box('HStep', IVORY(), (0, .2 + .3 * i, -33.6 - .5 * i), (11, .4, 1), .03) for i in range(3)]
for i in range(4): lathe('HCol', WHITE(), (-4.8 + 3.2 * i, 1.2, -35.2), [(.62, 0), (.62, .3), (.44, .5), (.4, 7), (.62, 7.3), (.62, 7.6), (0, 7.6)], 22)
box('HPed', IVORY(), (0, 9.3, -36.2), (12.4, 1.1, 4.2), .06); pic('HSign', 'sign_hall', (0, 9.3, -34.05), 6.6, 1.0 * 1.0, back=GOLDM()); box('HDoor', flat('Door3a7ad0', '3a7ad0', .5), (0, 3.6, -37.9), (3, 4.8, .2), .05)
for x in (-8.5, 8.5):
    for y in (3.6, 8.4): box('Dark', flat('PaneDark', '1c2438', .25), (x, y, -37.94), (2.2, 2.6, .1), 0); frame(x, y, -37.9, 2.2, 2.6)
box('HTow', TH, (0, 17, -42), (5, 6, 5), .05, 6); lathe('HDome', flat('DomeTeal', '2fa8a0', .5), (0, 20, -42), [(3.4, 0), (3.3, .9), (2.5, 2.3), (1.2, 3.2), (.2, 3.6), (.12, 5), (0, 5)], 30); ball('HBall', GOLDM(), (0, 25, -42), .4, None, sub=2)
q = random.Random(8)
for cx, cy, cz, k in ((-20, 34, -80, 3.2), (17, 43, -84, 3.8), (-4, 54, -88, 3), (36, 30, -80, 3.2), (-42, 46, -84, 4)):
    for i in range(7): ball('ViewCloud', mat('View_Cloud', 'ffffff', rough=1, glow=1), (cx + (i - 3) * k * .9, cy + q.uniform(-.3, .5) * k, cz), k * (1.25 - .25 * abs(i - 3)) * q.uniform(.9, 1.1), None, (1, .8, .6), 2)
finish('Main')

# ---------- the bank ----------
begin()
room(mat('Wall_sun', tex='plaster_sun', rough=.95, bump=.2), mat('Floor_bank', tex='tile_bank', rough=.4, bump=.3), 7, -6, 9, 10)
box('Cnt', WOOD(), (0, 1.5, 0), (8, 3, 1.6), .08, 4); box('CntT', flat('Marble', 'f4efe6', .25), (0, 3.08, .05), (8.3, .22, 2), .05); [box('CntP', GOLDM(), (x, 1.5, .84), (1.7, 1.9, .06), .03) for x in (-2.9, -.97, .97, 2.9)]; [box('CntP2', flat('BankGreen', '187a58', .6), (x, 1.5, .88), (1.5, 1.7, .06), .03) for x in (-2.9, -.97, .97, 2.9)]
pic('BSign', 'sign_bank', (0, 8.3, -5.8), 4.4, 1.65, back=GOLDM())
v = lathe('Vault', METAL(), (0, 4.5, -5.9), [(2.5, 0), (2.5, .3), (2.2, .4), (2.15, .3), (1.7, .3), (1.65, .42), (0, .42)], 48); v.rotation_euler.x = math.pi / 2
ring('VWheel', GOLDM(), (0, 4.5, -5.2), .8, .09, None, 'z'); [rod('VSp', GOLDM(), (0, 4.5, -5.2), (1.05 * math.sin(a), 4.5 + 1.05 * math.cos(a), -5.2), .06, None) for a in [i * math.pi / 3 for i in range(6)]]
for i in range(12): a = i * math.pi / 6; ball('VBolt', GOLDM(), (2.32 * math.sin(a), 4.5 + 2.32 * math.cos(a), -5.5), .13, None, sub=1)
for s in (1, -1): window(s * 5, 5.4, -5.95, 2, 4)
finish('Bank')

# ---------- the police station, which is also the chief's bedroom ----------
begin()
room(mat('Wall_sky', tex='plaster_sky', rough=.95, bump=.2), mat('Floor_boards', tex='floor', rough=.5, bump=.35), 7, -6, 9, 10)
Q = mat('Quilt', tex='quilt', rough=.95, bump=.5)
box('BedB', BLUE(), (-.9, .75, -1.9), (3.9, .8, 6.6), .1, 1); box('BedH', BLUE(), (-.9, 2.5, -5.3), (4.2, 3.8, .4), .2, 1, seg=5); star3(None, (-.9, 3.5, -5.06), .7, GOLDM()); box('BedF', BLUE(), (-.9, 1.2, 1.5), (4.2, 1.7, .3), .15, 1, seg=4); box('BedM', WHITE(), (-.9, 1.4, -2), (3.6, .7, 6.3), .15, 1, seg=4); box('BedQ', Q, (-.9, 1.62, -.6), (4.0, .72, 3.9), .22, 4, seg=5); box('BedP', WHITE(), (-.9, 2.1, -4.3), (2.8, 1.0, 1.0), .25, 1, puff=.12, rot=(-16, 0, 0))
pic('BedS', 'sign_bed', (-.9, 7.6, -5.9), 4.6, 1.72, back=GOLDM())
for i in range(8): rod('Bar', METAL(), (2.1 + i * .6, 0, -3), (2.1 + i * .6, 7, -3), .09, None)                        # a cell with one prisoner: see the Teddy prop
for y in (.3, 3.6, 7): box('BarH', METAL(), (4.4, y, -3), (5, .2, .22), .04)
box('CelB', WOOD(), (4.7, 1.1, -5), (3, .25, 1.5), .05, 4); window(4.7, 6.4, -5.95, 2, 1.6)
finish('Station')

# ---------- the kitchen ----------
begin()
room(mat('Wall_peach', tex='plaster_peach', rough=.95, bump=.2), mat('Floor_kitchen', tex='tile_kitchen', rough=.45, bump=.3), 7, -6, 9, 10)
window(0, 6.0, -5.95, 4, 3.6); CR = flat('CurtRed', 'f0605a', .9)
for s in (1, -1): [box('Cur', CR, (s * (1.5 + i * .34), 6.0, -5.5 + .07 * (i % 2)), (.38, 4.4, .24), .12, 1, seg=4) for i in range(4)]
rod('CurR', GOLDM(), (-3, 8.2, -5.5), (3, 8.2, -5.5), .09, None)
for s in (1, -1): box('Cab', flat('CabMint', '7fd0b8', .6), (s * 4.9, 1.6, -5.1), (3.8, 3.2, 1.7), .06); box('CabT', WHITE(), (s * 4.9, 3.28, -5.05), (4, .2, 1.9), .05); box('CabU', flat('CabMint', '7fd0b8', .6), (s * 5.1, 7.2, -5.4), (3.2, 2.6, 1.1), .06); [ball('CabK', GOLDM(), (s * 5.1 + q, 6.4, -4.8), .12, None, sub=1) for q in (-.3, .3)]; [box('CabL', flat('CabLine', '4fa890', .6), (s * 4.9 + q, 1.6, -4.23), (1.6, 2.5, .05), .03) for q in (-.9, .9)]
box('TblT', WOOD(), (0, 2.74, 0), (6.4, .22, 2.6), .07, 4); [box('TblL', WOOD(), (x, 1.32, z), (.32, 2.64, .32), .05, 4) for x in (-2.9, 2.9) for z in (-1, 1)]
box('ChA', BLUE(), (1.7, 1.4, -2.1), (2.1, .2, 1.8), .06); box('ChAB', BLUE(), (1.7, 3.0, -3.0), (2.1, 2.6, .2), .1); [box('ChAL', BLUE(), (1.7 + x, .66, -2.1 + z), (.2, 1.3, .2), .04) for x in (-.8, .8) for z in (-.7, .7)]
for i, (c, w) in enumerate((('e63c3c', 1.9), ('ffcf2e', 1.7), ('3aa0f0', 1.85), ('4ccf7a', 1.6))): box('Bks', flat('Bks' + c, c), (-1.8, .25 + i * .48, -2.0), (w, .46, 1.5), .05)
pic('KDr', 'drawing', (-4.95, 5.0, -5.85), 1.8, 1.4)
finish('Kitchen')

# ---------- the old council room, back when grown-ups were in charge ----------
begin()
room(mat('Wall_beige', tex='plaster_beige', rough=.95, bump=.2), mat('Floor_boards', tex='floor', rough=.5, bump=.35), 7, -6, 9, 10)
box('CtT', WOOD(), (0, 2.74, 0), (8, .24, 3), .08, 4); [box('CtL', WOOD(), (x, 1.3, 0), (.5, 2.6, 2.2), .05, 4) for x in (-3.2, 3.2)]; box('CtF', WOOD(), (0, 1.7, 1.2), (6, 1.6, .14), .04, 4)
pic('CPlan', 'plan', (-4.2, 6.2, -5.85), 3.4, 2.27, back=GOLDM()); pic('CMay', 'sign_mayor', (.3, 8.6, -5.85), 3.4, 1.27, back=GOLDM()); window(4.6, 5.8, -5.95, 2.4, 4.2)
for i in range(3):
    for j in range(7 + 3 * i): box('Pap', WHITE(), (-5.6 + 1.5 * i + .05 * math.sin(j * 5), .08 + j * .14, -4.6 + .05 * math.cos(j * 3)), (1.1, .12, 1.4), .02, rot=(0, 9 * math.sin(j * 7), 0))
finish('Council')

# ---------- Dad's room: the chest of drawers stands against the left wall ----------
begin()
room(mat('Wall_mint', tex='plaster_mint', rough=.95, bump=.2), mat('Floor_boards', tex='floor', rough=.5, bump=.35), 6, -6, 9, 10)
DX = -4.6; box('ChT', WOOD(), (DX, 5.0, 0), (2.6, .24, 5), .06, 4); box('ChBk', WOOD(), (DX - 1.1, 2.5, 0), (.16, 5, 4.7), .03, 4); [box('ChS', WOOD(), (DX, 2.5, s * 2.3), (2.4, 5, .2), .04, 4) for s in (1, -1)]; box('ChBm', WOOD(), (DX, .2, 0), (2.3, .3, 4.6), .03, 4)
for y in (4.1, 2.75): box('ChD', flat('DrawerW', 'c88a52', .6), (DX + 1.1, y, 0), (.24, 1.2, 4.3), .06); [ball('ChK', GOLDM(), (DX + 1.3, y, z), .14, None, sub=2) for z in (-1, 1)]
box('ChDv', WOOD(), (DX + .9, 2.05, 0), (.3, .12, 4.4), .02, 4)
pic('DDr', 'drawing', (1.2, 6.2, -5.85), 3.0, 2.33, back=RED()); window(-2.8, 6.0, -5.95, 2.4, 3.4); box('DRug', flat('RugSun', 'ffd87a', .95), (.4, .03, .3), (5.4, .06, 5.4), .02); box('DRug2', flat('RugCoral', 'ff8f6e', .95), (.4, .045, .3), (4.6, .06, 4.6), .02)
box('DBed', WOOD(), (3.9, .9, -3.4), (3.4, 1, 4.6), .08, 4); box('DBedQ', flat('DQuilt', '5aa8e0', .95), (3.9, 1.6, -3.1), (3.5, .7, 4.2), .2, 1, seg=4); lathe('DVase', BLUE(), (DX + .1, 5.12, -1.5), [(.3, 0), (.42, .3), (.2, .8), (.26, .95), (0, .95)], 20)
for i in range(5): rod('DvS', flat('Stem', '4c9a48'), (DX + .1, 5.9, -1.5), (DX + .1 + .4 * math.sin(i * 1.3), 6.8 + .1 * (i % 2), -1.5 + .4 * math.cos(i * 1.3)), .04, None, 5); ball('DvF', flat('Flw' + FL[i % 4], FL[i % 4]), (DX + .1 + .4 * math.sin(i * 1.3), 6.85 + .1 * (i % 2), -1.5 + .4 * math.cos(i * 1.3)), .24, None, (1, .7, 1), 2)
finish('Den')

# ---------- the courtroom ----------
begin()
room(mat('Wall_sky', tex='plaster_sky', rough=.95, bump=.2), mat('Floor_boards', tex='floor', rough=.5, bump=.35), 8, -7, 15, 12); wall(mat('Wall_sky'), 'f', 15, -8, 8, 0, 12)
box('JWain', WOOD(), (0, 2.6, -6.8), (15.8, 5.2, .3), .05, 5); box('JPlat', WOOD(), (0, 1.45, -5.0), (7.2, 2.9, 3.6), .05, 4); box('JFr', WOOD(), (0, 2.45, -2.8), (7.4, 4.9, .7), .08, 4); box('JTop', WOOD(), (0, 4.98, -2.95), (7.8, .22, 1.6), .06, 4)
for x in (-2.5, 2.5): box('JPan', flat('PanRed', 'c62a3c', .6), (x, 2.5, -2.43), (1.7, 3.2, .08), .05); box('JPanG', GOLDM(), (x, 2.5, -2.46), (1.9, 3.4, .06), .05)
pic('JOrd', 'sign_order', (0, 10.1, -6.7), 5.2, 1.95, back=GOLDM()); star3(None, (0, 2.7, -2.4), 1.05, GOLDM(), th=.16)
for s in (1, -1): rod('JPole', GOLDM(), (s * 4.9, 0, -5.6), (s * 4.9, 9.2, -5.6), .09, None); ball('JPt', GOLDM(), (s * 4.9, 9.3, -5.6), .24, None, sub=2); [box('JFlag', flat('Flag' + c, c), (s * (4.9 + .28 + .46 * i), 7.2, -5.6 + .1 * (i % 2)), (.5, 3.2, .14), .06, 1, seg=3) for i, c in enumerate(('3aa0f0', 'ffd23c', '3aa0f0'))]
for s in (1, -1): window(s * 6.3, 8, -6.9, 1.9, 3.6)
for z in (6.5, 10): bench(-3.9, 0, z, 5.6, 180); bench(3.9, 0, z, 5.6, 180)
plane('JRug', flat('RugRed', 'd8404c', .95), (0, .02, 4.5), 2, 17, 'y')
for x in (-5.5, 0, 5.5): box('Pane', SKYG(), (x, 7.4, 14.95), (2.4, 4, .05), 0); frame(x, 7.4, 14.9, 2.4, 4, 180)
finish('Court')

# ---------- props ----------
def cap_prop(n, *a): e = prop(n); cap(e, *a)
cap_prop('DotCap', '2f6fe0', '16244e', '12131c', 1.14)
for n, t, w, h in (('Slip', 'slip_drive', .9, 1.1), ('SlipBlank', 'slip_blank', .9, 1.1), ('SlipCoffee', 'slip_coffee', .9, 1.1), ('Law', 'law', 1, 1.4)): e = prop(n); pic(n, t, (0, 0, 0), w, h, parent=e, th=.03)
e = prop('Cuff'); [box('CuS', METAL(), (s * .55, 0, 0), (.11, .26, 1.2), .04, 1, e) for s in (1, -1)]; [box('CuF', METAL(), (0, 0, s * .55), (1.2, .26, .11), .04, 1, e) for s in (1, -1)]; box('CuB', GOLDM(), (0, 0, .63), (.26, .2, .1), .03, 1, e)
e = prop('Chain'); [ring('CnR', METAL(), ((i - 2) * .19, 0, 0), .11, .03, e, 'z' if i % 2 else 'y', 12) for i in range(5)]
e = prop('Badge'); lathe('BdD', GOLDM(), (0, 0, 0), [(0, -.05), (.56, -.05), (.6, 0), (.56, .06), (.48, .03), (0, .03)], 40, e).rotation_euler.x = math.pi / 2; star3(e, (0, .03, .04), .44, flat('GoldL', 'ffe27a', .25, .5), th=.12); pic('BdP', 'sign_mayor', (0, -.68, .02), 1.0, .375, parent=e, back=GOLDM(), th=.06)
e = prop('Hammer'); rod('HmH', YELL(), (0, -.3, 0), (0, 1.5, 0), .1, e); [lathe('HmB', RED(), (0, 1.6, s * .05), [(.3, 0), (.34, .06), (.3, .12), (.34, .18), (.3, .24), (.34, .3), (.44, .36), (.46, .6), (.4, .66), (0, .66)], 24, e).__setattr__('rotation_euler', (-s * math.pi / 2, 0, 0)) for s in (1, -1)]; lathe('HmM', YELL(), (0, 1.32, 0), [(0, 0), (.3, 0), (.34, .1), (.34, .46), (.3, .56), (0, .56)], 20, e)
e = prop('Block'); lathe('BkL', WOOD(), (0, 0, 0), [(0, 0), (.7, 0), (.74, .06), (.7, .2), (0, .2)], 30, e)
e = prop('Box'); [box('BxS', flat('Crate', 'd89a54', .8), (0, .5, 0), (2.0, .98, 1.5), .05, 1, e)]; [box('BxR', flat('CrateD', 'b8743a', .8), (0, y, .76), (2.0, .16, .06), .02, 1, e) for y in (.1, .9)]; [box('BxR', flat('CrateD', 'b8743a', .8), (s * .92, .5, .76), (.16, .98, .07), .02, 1, e) for s in (1, -1)]; star3(e, (0, .5, .77), .28, YELL())
e = prop('Hole'); N = 22; rr = [1.15 + .22 * math.sin(i * 2.4) + .12 * math.cos(i * 4.1) for i in range(N)]
def blob(n, m, k, y): me = bpy.data.meshes.new(n); me.from_pydata([P(0, y, 0)] + [P(rr[i] * k * math.sin(i * TAU / N), y, rr[i] * k * .8 * math.cos(i * TAU / N)) for i in range(N)], [], [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)]); link(n, me, m, e, None, 0)
blob('HlA', flat('HoleEdge', '8a8690', .95), 1.16, .02); blob('HlB', flat('HoleMid', '3a3640', .95), .98, .03); blob('HlC', flat('HoleDark', '141218', 1), .8, .04)
e = prop('Patch'); blob('PtA', flat('Tar', '34323c', .7), 1.25, .05); star3(e, (0, .07, 0), .5, YELL(), 90, .02)
e = prop('Cone'); O = flat('ConeO', 'ff7a22', .5); box('CoB', O, (0, .07, 0), (1.1, .14, 1.1), .05, 1, e); lathe('CoC', O, (0, .1, 0), [(.42, 0), (.1, 1.5), (0, 1.5)], 24, e); lathe('CoW', WHITE(), (0, .1, 0), [(.34, .42), (.25, .82)], 24, e)
e = prop('Plate'); lathe('PlP', WHITE(), (0, 0, 0), [(0, .04), (.5, .04), (.82, .14), (.84, .17), (.5, .09), (0, .09)], 36, e); q = random.Random(2); [ball('Pea', flat('Pea', '6cc63c', .5), (.44 * math.sqrt(k / 46) * math.sin(k * 2.4), .15 + .2 * (1 - k / 46) * q.random() + .12 * (1 - k / 46), .44 * math.sqrt(k / 46) * math.cos(k * 2.4)), .088, e, sub=1) for k in range(46)]
e = prop('Fork'); rod('FkH', METAL(), (0, -.5, 0), (0, .55, 0), .045, e); box('FkB', METAL(), (0, .6, 0), (.26, .12, .05), .02, 1, e); [box('FkT', METAL(), (x, .8, 0), (.045, .34, .04), .01, 1, e) for x in (-.1, 0, .1)]; ball('FkP', flat('Pea', '6cc63c'), (0, .96, 0), .1, e, sub=2)
e = prop('Mug'); lathe('MgB', RED(), (0, 0, 0), [(0, 0), (.3, 0), (.34, .05), (.34, .72), (.29, .72), (.29, .55), (0, .55)], 26, e); lathe('MgC', flat('Coffee', '4a2a18', .3), (0, .6, 0), [(.29, 0), (0, .001)], 24, e); ring('MgH', RED(), (.42, .38, 0), .19, .055, e, 'z', 16)
e = prop('Juice'); box('JuB', flat('JuiceP', 'a04ad0', .6), (0, .5, 0), (.62, 1, .42), .04, 1, e); box('JuL', YELL(), (0, .5, .215), (.5, .44, .02), .01, 1, e); ball('JuG', flat('JuiceG', '7a2ab0', .5), (0, .5, .22), .14, e, (1, 1, .3), 2); rod('JuS', WHITE(), (.14, .98, 0), (.2, 1.5, .06), .04, e, 6)
e = prop('Pig'); PK = flat('PigPink', 'ff9ab8', .4); ball('PgB', PK, (0, 1.0, 0), .95, e, (1.0, .9, 1.25)); lathe('PgN', flat('PigNose', 'ff7aa0', .4), (0, .98, 1.1), [(0, .26), (.3, .24), (.34, 0)], 22, e).rotation_euler.x = -math.pi / 2 + math.pi
for s in (1, -1): ball('PgE', BLACK(), (s * .36, 1.26, .99), .1, e, (1, 1.3, .6), 2); ball('PgNo', flat('PigDk', 'b0406a'), (s * .12, .98, 1.36), .07, e, (1, 1.2, .4), 2); lathe('PgEr', PK, (s * .5, 1.65, .45), [(.26, 0), (.18, .25), (0, .46)], 12, e); [lathe('PgL', PK, (s * .5, 0, z), [(0, 0), (.24, 0), (.26, .5)], 14, e) for z in (.55, -.55)]
box('PgS', flat('PigDk', 'b0406a'), (0, 1.84, 0), (.5, .06, .12), .02, 1, e)
e = prop('Coin'); lathe('CoinB', GOLDM(), (0, 0, 0), [(0, -.05), (.28, -.05), (.31, 0), (.28, .05), (0, .05)], 24, e)
e = prop('Coins'); q = random.Random(5); [lathe('CnP', GOLDM(), (q.uniform(-.1, .1) + x, .1 * j, q.uniform(-.1, .1) + z), [(0, 0), (.34, 0), (.36, .05), (.34, .09), (0, .09)], 18, e) for x, z, n in ((0, 0, 12), (.8, .1, 8), (-.8, .2, 9), (.4, .6, 5), (-.35, .65, 4)) for j in range(n)]
e = prop('Moth'); ball('MtB', flat('MothB', '7a6652', .9), (0, 0, 0), .1, e, (.7, .7, 1.8), 2)
for n, s in (('MothL', 1), ('MothR', -1)): e = prop(n); ball('MtW', flat('MothW', 'cdb898', .95), (s * .24, 0, .02), .26, e, (1, .08, .75), 2); ball('MtS', flat('MothB'), (s * .28, .02, .02), .08, e, (1, .2, 1), 1)
e = prop('Stamp'); lathe('StH', WOOD(), (0, 0, 0), [(0, .0), (.32, 0), (.34, .05), (.32, .22), (.12, .34), (.1, .7), (.2, .84), (.16, 1.02), (0, 1.06)], 24, e); lathe('StR', RED(), (0, -.06, 0), [(0, 0), (.3, 0), (.3, .08)], 24, e)
e = prop('Paddle'); rod('PdH', WHITE(), (0, -.4, 0), (0, 1.7, 0), .08, e); SR = mat('Pic_stop', tex='stop', rough=.85)
for f, z in ((0, .05), (math.pi, -.05)):
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=8, radius=1.0); uv = bm.loops.layers.uv.verify(); bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi / 8, 3, 'Z'))
    for fc in bm.faces:
        for l in fc.loops: l[uv].uv = (l.vert.co.x / 2.06 + .5, l.vert.co.y / 2.06 + .5)
    me = bpy.data.meshes.new('PdF'); bm.to_mesh(me); bm.free(); o = link('PdF', me, SR, e, P(0, 2.5, z), 0); o.rotation_euler = (math.pi / 2, 0, f)
e = prop('Teddy'); TB, TL = flat('TedB', 'c0813e', .95), flat('TedL', 'f0cf98', .95); ball('TdB', TB, (0, .62, 0), .6, e, (1, 1.1, .85)); ball('TdT', TL, (0, .6, .2), .42, e, (1, 1.1, .85)); ball('TdH', TB, (0, 1.55, .05), .5, e); ball('TdM', TL, (0, 1.42, .44), .2, e, (1.1, .85, .8), 2); ball('TdN', BLACK(), (0, 1.5, .62), .07, e, sub=2)
for s in (1, -1): ball('TdE', TB, (s * .4, 1.95, 0), .19, e, (1, 1, .6), 2); ball('TdY', BLACK(), (s * .18, 1.66, .48), .06, e, sub=2); ball('TdA', TB, (s * .62, .85, .18), .23, e, (1, 1.6, 1), 2); ball('TdL', TB, (s * .38, .2, .55), .26, e, (1, 1, 1.5), 2); ball('TdP', TL, (s * .38, .2, .92), .17, e, (1, 1, .4), 2)
# the pedal car of the police: a real siren light
e = prop('Pedal'); box('PcB', BLUE(), (0, .95, 1.15), (2.1, 1.0, 1.8), .3, 1, e, seg=5); box('PcBk', BLUE(), (0, 1.05, -1.25), (2.1, 1.2, .7), .25, 1, e, seg=5); box('PcF', BLUE(), (0, .5, 0), (2.0, .22, 3.4), .08, 1, e); [box('PcS', WHITE(), (s * .98, .95, -.25), (.16, .9, 1.7), .07, 1, e) for s in (1, -1)]; box('PcBar', WHITE(), (0, .62, 2.1), (2.2, .3, .2), .08, 1, e); star3(e, (0, 1.05, 2.06), .34, YELL())
for s in (1, -1):
    ball('PcLm', YELL(), (s * .72, 1.12, 2.02), .17, e, (1, 1, .5), 2); star3(e, (s * 1.08, .95, -.25), .32, YELL()).rotation_euler.z = s * math.pi / 2
    for z in (1.25, -1.2): o = lathe('PcW', BLACK(), (s * 1.12, .46, z), [(0, -.16), (.34, -.16), (.46, -.1), (.46, .1), (.34, .16), (0, .16)], 22, e); o.rotation_euler.y = math.pi / 2; o = lathe('PcH', YELL(), (s * 1.12, .46, z), [(0, -.18), (.2, -.18), (.2, .18), (0, .18)], 14, e); o.rotation_euler.y = math.pi / 2
ring('PcSt', BLACK(), (0, 1.75, .35), .34, .06, e, 'z'); rod('PcStR', BLACK(), (0, 1.4, .8), (0, 1.74, .36), .05, e); rod('PcPl', METAL(), (.8, 1.4, -1.35), (.8, 3.1, -1.35), .06, e)
for n, c in (('SirenR', 'ff3626'), ('SirenB', '3a6cff')): e = prop(n); lathe(n + 'L', mat('View_' + n, c, rough=1, glow=1), (.8, 3.1, -1.35), [(.3, 0), (.3, .3), (.18, .5), (0, .55)], 18, e)
# Dad's car: open top, so everybody inside can be seen
e = prop('Car'); CC, CI = flat('CarCoral', 'ff6f5a', .3), flat('CarCream', 'fff0d0', .6)
box('CrH', CC, (0, 1.35, 3.0), (3.9, 1.5, 3.3), .4, 1, e, seg=6); box('CrB', CC, (0, 1.35, -3.2), (3.9, 1.5, 2.3), .4, 1, e, seg=6); box('CrFl', BLACK(), (0, .7, -.3), (3.6, .2, 4.2), .04, 1, e); [box('CrD', CC, (s * 1.82, 1.4, -.35), (.26, 1.4, 4.2), .1, 1, e, seg=4) for s in (1, -1)]; [box('CrHn', METAL(), (s * 1.97, 1.72, -.9), (.06, .1, .5), .02, 1, e) for s in (1, -1)]
box('CrSt', CI, (0, 1.0, -1.1), (3.3, .5, 1.7), .15, 1, e, seg=4); box('CrSb', CI, (0, 2.0, -2.0), (3.3, 2.0, .5), .2, 1, e, rot=(-8, 0, 0), seg=4); box('CrDs', CI, (0, 1.9, 1.35), (3.5, .5, .4), .12, 1, e, seg=4)
[rod('CrWf', CI, (s * 1.7, 2.0, 1.5), (s * 1.55, 3.3, .95), .08, e) for s in (1, -1)]; rod('CrWt', CI, (-1.58, 3.3, .95), (1.58, 3.3, .95), .08, e); ring('CrWh', BLACK(), (.85, 2.2, .78), .42, .06, e, 'z')
for s in (1, -1):
    lathe('CrL', mat('View_CarLamp', 'fff6d0', rough=1, glow=1), (s * 1.3, 1.5, 4.6), [(0, .1), (.3, .06), (.36, 0)], 22, e).rotation_euler.x = math.pi / 2; ring('CrLr', METAL(), (s * 1.3, 1.5, 4.62), .36, .05, e, 'z'); box('CrT', flat('TailR', 'd01a1a', .4), (s * 1.4, 1.5, -4.36), (.6, .3, .1), .05, 1, e)
    for z in (2.9, -3.0): o = lathe('CrW', BLACK(), (s * 1.84, .74, z), [(0, -.26), (.5, -.26), (.74, -.2), (.74, .2), (.5, .26), (0, .26)], 26, e); o.rotation_euler.y = math.pi / 2; o = lathe('CrHb', CI, (s * 1.88, .74, z), [(0, -.27), (.4, -.27), (.4, .27), (0, .27)], 20, e); o.rotation_euler.y = math.pi / 2
box('CrBu', METAL(), (0, .8, 4.7), (3.7, .32, .26), .1, 1, e); box('CrBu', METAL(), (0, .8, -4.4), (3.7, .32, .26), .1, 1, e); [box('CrG', METAL(), (0, 1.14 + i * .17, 4.64), (1.5, .07, .08), .02, 1, e) for i in range(4)]
e = prop('Drawer'); DW = flat('DrawerW', 'c88a52', .6); box('DwF', DW, (0, 0, 0), (.24, 1.3, 4.3), .06, 1, e); box('DwB', WOOD(), (-1.0, -.55, 0), (2.0, .1, 4.1), .02, 4, e); [box('DwS', WOOD(), (-1.0, -.1, s * 2.0), (2.0, .9, .1), .02, 4, e) for s in (1, -1)]; [ball('DwK', GOLDM(), (.2, 0, z), .14, e, sub=2) for z in (-1, 1)]; [box('DwC', flat('Sock' + c, c, .95), (-.9 + .2 * (i % 2), -.32, -1.5 + i * .62), (1.1, .34, .5), .14, 1, e, seg=4, rot=(0, 12 * (-1) ** i, 0)) for i, c in enumerate(('ff8f6e', '5aa8e0', 'ffd23c', '4ccf7a', 'ff8fc8', 'f4f0e6'))]
e = prop('Throne'); LR = flat('ThrRed', 'b8283c', .5); box('ThB', LR, (0, 3.6, -.95), (2.9, 5.0, .5), .25, 1, e, seg=6); box('ThF', GOLDM(), (0, 3.6, -1.0), (3.1, 5.2, .36), .25, 1, e, seg=6); box('ThS', LR, (0, 1.2, .1), (2.8, .6, 2.1), .2, 1, e, seg=5); [box('ThA', GOLDM(), (s * 1.95, 2.3, 0), (.3, .25, 1.8), .1, 1, e, seg=4) for s in (1, -1)]; [box('ThAp', GOLDM(), (s * 1.95, 1.4, .5), (.22, 1.7, .22), .05, 1, e) for s in (1, -1)]; star3(e, (0, 5.6, -.66), .5, GOLDM()); lathe('ThP', METAL(), (0, 0, 0), [(1.1, 0), (1.1, .14), (.2, .3), (.2, 1), (0, 1)], 24, e)
e = prop('Mic'); rod('McP', METAL(), (0, 0, 0), (0, 1, 0), .06, e); lathe('McB', BLACK(), (0, 0, 0), [(0, 0), (.6, 0), (.6, .08), (.1, .16)], 24, e)
e = prop('MicTop'); ball('McH', BLACK(), (0, .2, 0), .2, e, sub=2); lathe('McN', METAL(), (0, -.25, 0), [(.07, 0), (.14, .32)], 14, e)
e = prop('Stage'); box('SgB', WOOD(), (0, .5, 0), (6, 1, 3.4), .06, 4, e); pic('SgS', 'sign_sorry', (0, 7.9, -1.5), 4.2, 1.58, parent=e, back=GOLDM()); [rod('SgP', WHITE(), (s * 2.0, 1, -1.6), (s * 2.0, 8.6, -1.6), .1, e) for s in (1, -1)]
e = prop('Statue'); box('SuP', IVORY(), (0, 1.1, 0), (3.2, 2.2, 3.2), .1, 1, e); box('SuP2', IVORY(), (0, 2.25, 0), (3.6, .3, 3.6), .08, 1, e); pic('SuS', 'sign_secret', (0, 1.15, 1.62), 2.7, 1.01, parent=e, back=RED()); N = 72; prof = [(.02, 7.9), (.42, 7.8), (.68, 7.4), (.74, 6.9), (.9, 6.5), (1.35, 6.15), (1.5, 5.4), (1.48, 4.2), (1.56, 3.1), (1.72, 2.44)]; vs = []
for j, (r, y) in enumerate(prof): g = .13 * max(0, (j - 3) / 6); vs += [P(r * (1 + g * math.sin(i * TAU / N * 9 + .25 * j)) * math.sin(i * TAU / N), y, r * (1 + g * math.sin(i * TAU / N * 9 + .25 * j)) * .82 * math.cos(i * TAU / N)) for i in range(N)]
me = bpy.data.meshes.new('Sheet'); me.from_pydata(vs, [], [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i)[::-1] for j in range(len(prof) - 1) for i in range(N)]); link('Sheet', me, flat('Sheet', 'eef2fb', .95), e, None, 60); ring('SuR', RED(), (0, 5.2, 0), 1.52, .07, e, n=40)
e = prop('Shovel'); rod('ShH', WOOD(), (0, -1.2, 0), (0, 1.4, 0), .08, e); box('ShG', RED(), (0, 1.5, 0), (.6, .14, .14), .05, 1, e); box('ShB', METAL(), (0, -1.65, 0), (.8, 1.0, .1), .08, 1, e)
e = prop('Sandwich'); BR = flat('Bread', 'f0c890', .9); box('SwA', BR, (0, .1, 0), (.9, .18, .8), .08, 1, e); box('SwL', flat('Pea', '6cc63c'), (0, .22, 0), (.98, .08, .88), .03, 1, e); box('SwC', YELL(), (0, .28, 0), (.9, .07, .82), .02, 1, e); box('SwB', BR, (0, .4, 0), (.9, .18, .8), .08, 1, e)
e = prop('Dock'); [box('DkF', WOOD(), c, s, .05, 4, e) for c, s in (((0, 1.2, 1.25), (3.9, 2.4, .2)), ((-1.9, 1.2, 0), (.2, 2.4, 2.6)), ((1.9, 1.2, 0), (.2, 2.4, 2.6)), ((0, 2.45, 1.3), (4.2, .18, .5)))]; box('DkP', GOLDM(), (0, 1.25, 1.36), (2.8, 1.5, .06), .03, 1, e); box('DkP2', flat('PanRed', 'c62a3c'), (0, 1.25, 1.39), (2.6, 1.3, .06), .03, 1, e)
e = prop('Snow'); ball('SnB', WHITE(), (0, 0, 0), .1, e, sub=1)
for n, c in (('Leaf', 'f08a2c'), ('ConfR', 'ff5a5a'), ('ConfY', 'ffd23c'), ('ConfB', '3aa0f0')): e = prop(n); box(n + 'B', flat(n + 'M', c), (0, 0, 0), (.2, .03, .26), .01, 1, e)
e = prop('SnowCap'); ball('SnC', WHITE(), (0, 0, 0), .62, e, (1, .35, 1), 2)
e = prop('Paper'); box('PpB', WHITE(), (0, 0, 0), (.7, .02, .95), .005, 1, e); [box('PpL', flat('PpLine', '8a93a8'), (0, .014, -.3 + .15 * i), (.5, .004, .04), 0, 1, e) for i in range(5)]
e = prop('Whistle'); ball('WsB', GOLDM(), (0, 0, 0), .15, e, sub=2); box('WsT', GOLDM(), (0, .05, .17), (.12, .1, .26), .03, 1, e)
export('kidtown')
