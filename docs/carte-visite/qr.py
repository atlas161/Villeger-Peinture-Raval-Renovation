"""QR code minimal, sans dépendance : version 3 (29x29), correction M, mode octet (<= 42 caractères).

Usage : python docs/carte-visite/qr.py "https://vprr.fr/contact.html" docs/carte-visite/qr-contact.svg
Le SVG produit est vectoriel (un rectangle par suite de modules sombres), sans marge : la marge blanche
(« quiet zone ») est donnée par le cadre blanc de la carte.
"""
import sys

VERSION, SIZE, DATA_CW, EC_CW = 3, 29, 44, 26

# --- Reed-Solomon sur GF(256), polynôme 0x11D ---
EXP, LOG = [0] * 512, [0] * 256
x = 1
for i in range(255):
    EXP[i], LOG[x] = x, i
    x <<= 1
    if x & 0x100:
        x ^= 0x11D
for i in range(255, 512):
    EXP[i] = EXP[i - 255]


def gmul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def rs_ecc(data, n):
    gen = [1]
    for i in range(n):  # produit des (x - a^i)
        gen = [a ^ gmul(b, EXP[i]) for a, b in zip(gen + [0], [0] + gen)]
    rem = list(data) + [0] * n
    for i in range(len(data)):
        c = rem[i]
        if c:
            for j in range(1, n + 1):
                rem[i + j] ^= gmul(gen[j], c)
    return rem[len(data):]


def codewords(text):
    b = text.encode('utf-8')
    if len(b) > 42:
        raise SystemExit('Texte trop long pour la version 3-M (42 octets max).')
    bits = '0100' + format(len(b), '08b') + ''.join(format(c, '08b') for c in b)
    bits += '0' * min(4, DATA_CW * 8 - len(bits))
    bits += '0' * (-len(bits) % 8)
    data = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]
    pad = [0xEC, 0x11]
    k = 0
    while len(data) < DATA_CW:
        data.append(pad[k % 2])
        k += 1
    return data + rs_ecc(data, EC_CW)


def build(text):
    m = [[False] * SIZE for _ in range(SIZE)]   # m[y][x]
    f = [[False] * SIZE for _ in range(SIZE)]   # module de fonction

    def setf(xx, yy, dark):
        m[yy][xx], f[yy][xx] = dark, True

    for i in range(SIZE):                       # motifs de synchronisation
        setf(6, i, i % 2 == 0)
        setf(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (SIZE - 4, 3), (3, SIZE - 4)):  # repères + séparateurs
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                xx, yy = cx + dx, cy + dy
                if 0 <= xx < SIZE and 0 <= yy < SIZE:
                    setf(xx, yy, max(abs(dx), abs(dy)) not in (2, 4))
    for dy in range(-2, 3):                     # motif d'alignement (22, 22)
        for dx in range(-2, 3):
            setf(22 + dx, 22 + dy, max(abs(dx), abs(dy)) != 1)
    draw_format(setf, 0)                        # réserve les zones de format

    data = codewords(text)
    i, right = 0, SIZE - 1
    while right >= 1:
        if right == 6:
            right = 5
        for vert in range(SIZE):
            for j in range(2):
                xx = right - j
                upward = ((right + 1) & 2) == 0
                yy = SIZE - 1 - vert if upward else vert
                if not f[yy][xx] and i < len(data) * 8:
                    m[yy][xx] = (data[i >> 3] >> (7 - (i & 7))) & 1 == 1
                    i += 1
        right -= 2

    best = None
    for mask in range(8):
        mm = [row[:] for row in m]
        for yy in range(SIZE):
            for xx in range(SIZE):
                if not f[yy][xx] and MASKS[mask](xx, yy):
                    mm[yy][xx] = not mm[yy][xx]

        def setm(xx, yy, dark):
            mm[yy][xx] = dark
        draw_format(setm, mask)
        p = penalty(mm)
        if best is None or p < best[0]:
            best = (p, mm)
    return best[1]


MASKS = [
    lambda x, y: (x + y) % 2 == 0,
    lambda x, y: y % 2 == 0,
    lambda x, y: x % 3 == 0,
    lambda x, y: (x + y) % 3 == 0,
    lambda x, y: (x // 3 + y // 2) % 2 == 0,
    lambda x, y: x * y % 2 + x * y % 3 == 0,
    lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
    lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0,
]


def draw_format(setm, mask):
    data = (0 << 3) | mask                      # niveau M = 00
    rem = data
    for _ in range(10):
        rem = (rem << 1) ^ ((rem >> 9) * 0x537)
    bits = ((data << 10) | rem) ^ 0x5412

    def b(i):
        return (bits >> i) & 1 == 1
    for i in range(6):
        setm(8, i, b(i))
    setm(8, 7, b(6))
    setm(8, 8, b(7))
    setm(7, 8, b(8))
    for i in range(9, 15):
        setm(14 - i, 8, b(i))
    for i in range(8):
        setm(SIZE - 1 - i, 8, b(i))
    for i in range(8, 15):
        setm(8, SIZE - 15 + i, b(i))
    setm(8, SIZE - 8, True)                     # module sombre


def penalty(mm):
    p = 0
    for grid in (mm, [list(c) for c in zip(*mm)]):
        for row in grid:
            run, prev = 0, None
            for v in row + [None]:
                if v == prev:
                    run += 1
                else:
                    if run >= 5:
                        p += 3 + run - 5
                    run, prev = 1, v
    for y in range(SIZE - 1):
        for x in range(SIZE - 1):
            if mm[y][x] == mm[y][x + 1] == mm[y + 1][x] == mm[y + 1][x + 1]:
                p += 3
    dark = sum(v for row in mm for v in row)
    p += abs(dark * 20 - SIZE * SIZE * 10) // (SIZE * SIZE) * 10
    return p


def to_svg(mm, color='#261E16'):
    rects = []
    for y, row in enumerate(mm):
        x = 0
        while x < SIZE:
            if row[x]:
                s = x
                while x < SIZE and row[x]:
                    x += 1
                rects.append(f'M{s} {y}h{x - s}v1h-{x - s}z')
            else:
                x += 1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" shape-rendering="crispEdges">'
            f'<path fill="{color}" d="{"".join(rects)}"/></svg>\n')


if __name__ == '__main__':
    text, out = sys.argv[1], sys.argv[2]
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(to_svg(build(text)))
    print('QR écrit :', out)
