"""Bayraktar TB2 - 1:70 basilabilir maket.
Olculer: aciklik 12 m, boy 6.5 m, yukseklik 2.2 m. Siluet ve ayrinti yerleri Wikimedia Commons'taki
uc gorunus cizimi ve fotograflardan oranlandi. s: burun ucundan geriye metre, z: tekerlek altindan metre.
Calistirma: python tb2.py <klasor>"""
import os, sys
import numpy as np
from ortak import *

S = 1000.0 / 70.0
X = lambda s: -s * S
Z = lambda z: z * S
ZB = Z(0.93)                    # kanat alt yuzu (kokte)
ZS = ZB + 0.9                   # govde alt/ust ayrimi
YK = Z(1.36)                    # kanat ek yeri
DIH = 4.0
ZC = ZB + 1.7                   # dihedral donme ekseni (kanat ek yuzu buna gore egik)
YB = Z(1.13)                    # kuyruk kirisi ekseni
ZT = ZS + 2.7                   # kuyrugun kirise oturdugu duz yuz
ZA = Z(2.23)                    # kuyruk tepesi
I = np.eye(3)
TUM = box([-999, -999, -999], [999, 999, 999])
UZ = box([-999, -999, ZS], [999, 999, 999])     # ayrimin ustu

yanlar = lambda m: m + m.mirror([0, 1, 0])
xz = lambda pts: [(X(s), Z(z)) for s, z in pts]
yan = lambda pts, y0=-40, y1=40: prism_xz(xz(pts), y0, y1)


def cizgi(pts, en=0.42):
    kare = lambda p: CrossSection.square([en, en]).translate([p[0] - en/2, p[1] - en/2])
    c = [CrossSection.batch_hull([kare(a), kare(b)]) for a, b in zip(pts, pts[1:])]
    out = c[0]
    for q in c[1:]:
        out = out + q
    return out


def yan_cizgi(pts, en=0.42):            # yandan gorunuste (s,z), iki yuze de
    return cizgi(xz(pts), en).extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])


def ust_cizgi(pts, en=0.42):            # ustten gorunuste (s, y metre)
    return cizgi([(X(s), y*S) for s, y in pts], en).extrude(80).translate([0, 0, -20])


def cerceve(s0, z0, s1, z1, en=.4):
    return yan_cizgi([(s0, z0), (s1, z0), (s1, z1), (s0, z1), (s0, z0)], en)


# ------------------------------------------------------------ govde
UST_YARI = [(1, 0), (.95, .07), (.87, .24), (.78, .44), (.68, .63), (.56, .80), (.41, .92), (.22, .98), (0, 1)]
ALT_YARI = [(0, 1), (.62, 1), (.75, .96), (.85, .80), (.94, .42), (1, 0)]


def _sik(p, k=4):
    p = np.array(p, float)
    return np.vstack([a + (b - a)*np.arange(k)[:, None]/k for a, b in zip(p, p[1:])] + [p[-1:]])


def bel_govde(tablo, d=0.0, n=140):
    u, a = _sik(UST_YARI), _sik(ALT_YARI)
    sag = np.vstack([np.column_stack([a[:-1, 0], -a[:-1, 1]]), u])
    halka = np.vstack([sag, np.column_stack([-sag[1:-1, 0], sag[1:-1, 1]])[::-1]])
    return _orgu(tablo, d, n, len(halka), halka)


def loft(tablo, d=0.0, n=100, seg=64):
    """tablo: (s, yari_en, z_alt, z_genis, z_ust) metre"""
    return _orgu(tablo, d, n, seg, None)


def _orgu(tablo, d, n, seg, halka):
    t = np.array(sorted(tablo, key=lambda r: -r[0]), float)
    xs = -t[:, 0]*S
    xi = np.linspace(xs[0], xs[-1], n)
    w, zb, zw, zt = (pchip(xs, t[:, k]*S, xi) for k in range(1, 5))
    a = np.linspace(0, 2*np.pi, seg, endpoint=False)
    c, s = np.cos(a), np.sin(a)
    V = []
    for i, x in enumerate(xi):
        if halka is None:
            e = np.where(s >= 0, 2.4, 3.4)
            y = (w[i] - d) * np.sign(c)*np.abs(c)**(2/e)
            r = np.where(s >= 0, zt[i] - d - zw[i], zw[i] - zb[i] - d)
            z = zw[i] + r*np.sign(s)*np.abs(s)**(2/e)
        else:
            y = (w[i] - d)*halka[:, 0]
            z = zw[i] + np.where(halka[:, 1] >= 0, zt[i] - d - zw[i], zw[i] - zb[i] - d)*halka[:, 1]
        V.append(np.column_stack([np.full(seg, x), y, z]))
    V = np.vstack(V).astype(np.float32)
    F = []
    for i in range(n - 1):
        for j in range(seg):
            p, q = i*seg + j, i*seg + (j+1) % seg
            F += [[p, q, q + seg], [p, q + seg, p + seg]]
    b = (n-1)*seg
    for j in range(1, seg - 1):
        F += [[0, j + 1, j], [b, b + j, b + j + 1]]
    F = np.array(F, np.uint32)
    m = Manifold(Mesh(vert_properties=V, tri_verts=F))
    if m.is_empty() or m.volume() < 0:
        m = Manifold(Mesh(vert_properties=V, tri_verts=F[:, ::-1].copy()))
    assert m.volume() > 0, "loft bozuk"
    return m


GT = [(0.00, .115, .640, .75, .86), (0.12, .21, .635, .77, .94), (0.35, .33, .630, .80, 1.01),
      (0.66, .42, .625, .83, 1.09), (1.00, .47, .620, .85, 1.17), (1.40, .50, .620, .88, 1.235),
      (1.80, .54, .618, .91, 1.29), (2.20, .60, .615, .95, 1.325), (2.60, .62, .620, .96, 1.345),
      (3.00, .50, .675, .97, 1.35), (3.40, .37, .750, 1.00, 1.34), (3.83, .25, .900, 1.08, 1.31)]
GOV = bel_govde(GT)
ZBEL = lambda s: float(pchip([r[0] for r in GT], [r[2] for r in GT], np.array([s]))[0])*S
# motor kaportasi ve yanlardaki silindir kapaklari
KT = [(2.95, .08, 1.10, 1.22, 1.33), (3.20, .29, .98, 1.20, 1.40), (3.83, .27, .98, 1.20, 1.40)]
KAPORTA = loft(KT)
SIS = loft([(3.12, .02, 1.00, 1.04, 1.08), (3.28, .10, .96, 1.07, 1.21), (3.74, .10, .96, 1.07, 1.21),
            (3.81, .07, .99, 1.07, 1.17)], 0, 60, 40)
SIS = (SIS.translate([0, Z(.32), 0]) + SIS.translate([0, -Z(.32), 0])) ^ UZ
govde_tam = GOV + KAPORTA + SIS

# NACA hava girisi (sirtta, 0.6 oyuk) ve kaporta on agzi
naca = prism_xy([(X(2.55), -.5), (X(2.55), .5), (X(2.82), 1.1), (X(3.02), 2.3), (X(3.02), -2.3), (X(2.82), -1.1)], ZS, 60)
agiz = (GOV - bel_govde(GT, .6, 140) - KAPORTA.translate([0, 0, -.6])) ^ naca
govde_tam = govde_tam - agiz

# panel cizgileri
kabuk = govde_tam - (bel_govde(GT, .32) + KAPORTA.translate([0, 0, -.32]) + SIS.translate([0, 0, -.32]))
oluk = yan_cizgi([(1.30, 1.045), (1.8, 1.14), (2.47, 1.20)], .4)
oluk += cerceve(1.29, .80, 1.50, .875) + cerceve(2.15, 1.085, 2.34, 1.165) + cerceve(.63, .715, .96, .745, .36)
nokta = CrossSection()
for s_, z_ in [(.30, .82), (.55, .72), (1.05, .72), (1.05, 1.0), (1.75, .80), (2.05, .80), (2.45, 1.05)]:
    nokta = nokta + CrossSection.circle(.36, 12).translate([X(s_), Z(z_)])
oluk += nokta.extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])
for s_ in (3.36, 3.46, 3.56, 3.66):             # silindir kapagi panjuru
    oluk += yan_cizgi([(s_, 1.02), (s_ + .03, 1.15)], .42)
ust = ust_cizgi([(.20, 0), (.24, .12), (.40, .22), (.68, .27), (.76, .16), (.76, -.16), (.68, -.27),
                 (.40, -.22), (.24, -.12), (.20, 0)], .4)      # burun ust kapagi
for k in (1, -1):
    ust += ust_cizgi([(1.45, k*.11), (2.45, k*.16), (3.05, k*.19)], .42)      # sirt cizgileri
    ust += ust_cizgi([(1.28, k*.23), (1.50, k*.23), (1.50, k*.34), (1.28, k*.34), (1.28, k*.23)], .36)
ust += ust_cizgi([(1.04, -.07), (1.14, -.07), (1.14, .07), (1.04, .07), (1.04, -.07)], .36)
for s_ in (1.27, 2.20):
    ust += prism_xy([(X(s_) + .55*np.cos(t), .55*np.sin(t)) for t in np.linspace(0, 6.28, 14)], -20, 60) \
        - prism_xy([(X(s_) + .2*np.cos(t), .2*np.sin(t)) for t in np.linspace(0, 6.28, 10)], -20, 60)
ust += box([X(3.22) - .2, -5, -20], [X(3.22) + .2, 5, 60])      # kaporta eki
oluk += ust ^ box([-999, -999, ZS + .4], [999, 999, 99])
govde_tam = govde_tam - (kabuk ^ oluk)


def anten(s, z_taban, boy, veter, asagi=False):
    """geriye yatik bicak anten, 0.9 kalin"""
    k = -1 if asagi else 1
    z0 = Z(z_taban) - k*.6
    return prism_xz([(X(s), z0), (X(s) - veter*.55, z0 + k*(boy + .6)), (X(s) - veter, z0 + k*(boy + .6)),
                     (X(s) - veter, z0)], -.45, .45)


# ------------------------------------------------------------ kanat koku ve kirisler
def kes(x_le, chord, y, t):
    return (X(x_le), chord*S, y, ZB, t*S)


KOK = kanat([kes(1.75, 2.00, Z(.20), .27), kes(2.12, 1.55, Z(.62), .26), kes(2.36, 1.12, Z(.95), .23),
             kes(2.50, .86, YK, .25), kes(2.50, .86, YK + .6, .25)])
KOK = yanlar(KOK)
zk = ZS/S
kiris1 = loft([(2.75, .03, zk - .05, zk + .06, zk + .14), (3.05, .112, zk - .08, zk + .09, ZT/S + .05),
               (6.45, .112, zk - .08, zk + .09, ZT/S + .05), (6.52, .08, zk - .03, zk + .09, ZT/S)], 0, 120, 48)
kiris1 = kiris1 ^ box([-999, -99, ZS], [999, 99, ZT])
KIRIS = yanlar(kiris1.translate([0, YB, 0]))
# kok ust yuzunde kapaklar
kp = CrossSection()
for k in (1, -1):
    for pts in ([(2.30, .50), (2.55, .55), (2.55, .95), (2.40, .86)], [(2.75, .56), (2.98, .56), (2.98, .92), (2.75, .98)],
                [(3.12, .50), (3.30, .50), (3.30, .80), (3.12, .76)]):
        kp += cizgi([(X(s), k*y*S) for s, y in pts + pts[:1]], .38)
KOK = KOK - ((KOK - KOK.translate([0, 0, -.25])) ^ kp.extrude(60).translate([0, 0, ZS]))
govde_tam = govde_tam + (KOK - agiz) + KIRIS
EK = np.array([0, np.cos(np.radians(DIH)), np.sin(np.radians(DIH))])
for k in (1, -1):                               # kok ucu dis kanadin egik yuzune gore kesilir
    n_ = EK*[1, k, 1]
    govde_tam = govde_tam.trim_by_plane((-n_).tolist(), float(-n_ @ [0, k*YK, ZC]))

ust = govde_tam ^ UZ
alt = govde_tam ^ box([-999, -999, -999], [999, 999, ZS])
# ayrim yuzeyi ustunde kalan kama uclari en az 0.46
ek = ust.slice(ZS + .01).extrude(.46).translate([0, 0, ZS])
for k in (1, -1):
    n_ = EK*[1, k, 1]
    ek = ek.trim_by_plane((-n_).tolist(), float(-n_ @ [0, k*YK, ZC]))
ust = ust + ek
ust = ust + anten(1.72, 1.268, 1.5, 1.8) + anten(2.38, 1.325, 1.3, 1.6)
# motor arkasi: gobek halkasi oyugu
ust = ust - (cyl((X(3.83) - .1, 0, Z(1.20)), (X(3.83) + .4, 0, Z(1.20)), 3.5)
             - cyl((X(3.83) - 1, 0, Z(1.20)), (X(3.83) + 1, 0, Z(1.20)), 2.6))

# ------------------------------------------------------------ alt govde ayrintilari
alt = alt + anten(2.20, .618, 1.6, 1.8, True) + anten(2.62, .622, 1.3, 1.5, True)
# burun alti iki mantar anten ve pitot
for y_ in (-3.2, 3.2):
    alt = alt + cyl((X(.42), y_, Z(.68)), (X(.42), y_, Z(.54)), .6) + cyl((X(.42), y_, Z(.56)), (X(.42), y_, Z(.56) - .7), .6, 1.0)
# burun yani duz antenler (alt yuzu 45 derece destekli: baskida ters durur)
for k in (1, -1):
    w_ = Z(.40)
    g_ = prism_yz([(k*(w_ - 1.0), Z(.74)), (k*(w_ + 2.3), Z(.74)), (k*(w_ + 2.3), Z(.74) + .6),
                   (k*(w_ + .9), Z(.74) + 2.0), (k*(w_ - 1.0), Z(.74) + 2.0)], X(.97), X(.68))
    alt = alt + g_
# burun takimi yuvasi kapak cizgisi ve karin kapaklari
kp = cizgi([(X(.36), -2.3), (X(1.12), -2.3), (X(1.12), 2.3), (X(.36), 2.3), (X(.36), -2.3)], .4)
kp += cizgi([(X(1.9), -3.2), (X(2.5), -3.2), (X(2.5), 3.2), (X(1.9), 3.2), (X(1.9), -3.2)], .4)
alt = alt - ((GOV - GOV.translate([0, 0, .3])) ^ kp.extrude(30))
# egzoz
egz = yan([(3.22, .80), (3.40, .655), (3.66, .655), (3.73, .70), (3.73, .93), (3.22, .93)], -.8, .8)
alt = alt + egz - cyl((X(3.74), 0, Z(.69)), (X(3.62), 0, Z(.69)), .42)
# kamera kuresi
SK, RK, ZK_ = 1.51, Z(.232), Z(.565)
kam = hull(cyl((X(SK), 0, Z(.74)), (X(SK), 0, ZK_), RK, seg=64),
           ball((X(SK), 0, ZK_), RK, 64) ^ box([X(SK) - 9, -9, -9], [X(SK) + 9, 9, ZK_]))
# buyuk mercek one, asagiya ve saga bakar; yaninda kucuk pencere
def bakis(yaw, egim_, r0, r1, r):
    a, b = np.radians(yaw), np.radians(egim_)
    u = np.array([np.cos(b)*np.cos(a), -np.cos(b)*np.sin(a), -np.sin(b)])
    c = np.array([X(SK), 0, ZK_])
    return cyl(c + u*r0, c + u*r1, r, seg=48)


mercek = lambda d: bakis(38, 18, RK - .65 - d, RK + 1, 1.5) + bakis(-12, 22, RK - .55 - d, RK + 1, .65)
kam = kam - mercek(0)
zh = ZK_ + 1.1
halka = cyl((X(SK), 0, zh - .2), (X(SK), 0, zh + .2), RK + 1) - cyl((X(SK), 0, 0), (X(SK), 0, 20), RK - .3, seg=64)
alt = alt + (kam - halka)

# ------------------------------------------------------------ kanatlar
KS = [kes(2.50, .86, YK, .25), kes(2.69, .70, Z(4.5), .150), kes(2.76, .63, Z(5.90), .118), kes(2.82, .54, Z(6.0), .095)]


def veter_x(y, a):
    ys = [k[2] for k in KS]
    return np.interp(y, ys, [k[0] for k in KS]) - a*np.interp(y, ys, [k[1] for k in KS])


def kalin(y, a):
    u = [0, .02, .07, .15, .27, .38, .52, .68, .84, .95, 1.0]
    f = [.30, .50, .72, .89, .99, 1.0, .93, .74, .46, .22, .10]
    return float(np.interp(a, u, f)*np.interp(y, [k[2] for k in KS], [k[4] for k in KS]))


dis = kanat(KS)


def mentese(y0, y1, a=.72):
    pts = lambda p: cizgi(p, .42)
    c = pts([(veter_x(y0, a), y0), (veter_x(y1, a), y1)])
    for y in (y0, y1):
        c = c + pts([(veter_x(y, a), y), (veter_x(y, 1.05), y)])
    return c.extrude(60).translate([0, 0, -10])


hat = mentese(Z(1.55), Z(3.45)) + mentese(Z(3.65), Z(5.55))
dis = dis - ((dis - dis.translate([0, 0, -.22])) ^ hat)
dis = dis - ((dis - dis.translate([0, 0, .2])) ^ hat)
# ust yuzde yakit kapagi ve erisim kapaklari
kp = CrossSection()
for s_, y_ in ((2.82, 1.95), (2.88, 3.0), (2.90, 4.6)):
    kp += cizgi([(X(s_) + .9, y_*S - 1.1), (X(s_) - .9, y_*S - 1.1), (X(s_) - .9, y_*S + 1.1),
                 (X(s_) + .9, y_*S + 1.1), (X(s_) + .9, y_*S - 1.1)], .36)
dis = dis - ((dis - dis.translate([0, 0, -.2])) ^ kp.extrude(60).translate([0, 0, -10]))


def alt_cikinti(y, s0, s1, derin, en):
    """kanat alti cikinti; kok tarafi 45 derece pahli (kanat dik basiliyor)"""
    yz = [(y - derin, ZB + .3), (y, ZB - derin), (y + en, ZB - derin), (y + en, ZB + .3)]
    yanp = [(X(s0), ZB + .3), (X(s0) - derin, ZB - derin), (X(s1) + derin, ZB - derin), (X(s1), ZB + .3)]
    return prism_yz(yz, -90, 0) ^ prism_xz(yanp, 0, 110)


for y in (1.75, 2.25):                          # bos askilar
    dis = dis + alt_cikinti(Z(y), 2.55, 3.35, 2.2, 1.5)
for y in (1.55, 2.9, 3.75, 4.55, 5.35):         # mentese kaportalari
    s_ = -veter_x(Z(y), .72)/S
    dis = dis + alt_cikinti(Z(y), s_ - .15, s_ + .13, .7, .5)
for y in (2.7, 4.6):                            # ust yuzde eyleyici kaportasi
    s_ = -veter_x(Z(y), .64)/S
    z_ = ZB + kalin(Z(y), .64) - .35
    dis = dis + hull(box([X(s_) - .3, Z(y), z_], [X(s_) + .3, Z(y) + .8, z_ + .75]),
                     box([X(s_) - 1.7, Z(y) + .6, z_], [X(s_) + 1.4, Z(y) + .8, z_ + .3]))
# hucum kenarinda kucuk sonda (alti 45 derece)
ya, xa = Z(2.64), veter_x(Z(2.64), 0)
dis = dis + prism_xy([(xa - .8, ya - 1.9), (xa + 1.2, ya + .1), (xa + 1.2, ya + .7), (xa - .8, ya + .7)], ZB + .2, ZB + 1.0)
# kanat ucu seyir isigi
yu = Z(5.90)
dis = dis + (hull(ball((veter_x(yu, .12), yu, ZB + .8), .75), ball((veter_x(yu, .35), yu, ZB + .8), .6))
             ^ box([-999, -999, ZB], [999, 999, 99]))
TAN = np.tan(np.radians(DIH))
dis = turn(dis, (1, 0, 0), DIH, (0, YK, ZC))
dis_sag = dis.mirror([0, 1, 0])

# ------------------------------------------------------------ ters V kuyruk
KAL = 1.45
egim = np.arctan2(YB, ZA - ZT)
yari = KAL/2/np.cos(egim)
s_te = lambda z: 6.47 - (z - ZT)*(6.47 - 6.28)/(ZA - ZT)         # firar kenari (z mm)
dis_yz = [(YB + yari, ZT), (1.2, ZA), (-1.2, ZA), (-YB - yari, ZT), (-YB + yari, ZT)]
ic_z = ZT + (YB - yari)/np.tan(egim)
dis_yz += [(0, ic_z), (YB - yari, ZT)]
FIN_P = prism_xz([(X(5.58), ZT), (X(5.69), ZA), (X(s_te(ZA)), ZA), (X(s_te(ZT)), ZT)], -40, 40)
kuyruk = prism_yz(dis_yz, X(6.6), X(5.4)) ^ FIN_P
# firar kenari duzlemi (baski tabani)
on_te = prism_xz([(X(s_te(0)), 0), (X(s_te(60)), 60), (40, 60), (40, 0)], -99, 99)


def yuz_dilim(k, ic, dis_):
    """k bacagin (+1 sol) orta duzleminden yatayda ic..dis_ mm arasi dilim"""
    f = lambda z, d: (k*(YB*(ZA - z)/(ZA - ZT) + d), z)
    return prism_yz([f(ZT - 3, ic), f(ZT - 3, dis_), f(ZA + 1, dis_), f(ZA + 1, ic)], X(9), X(4))


dumen_s = lambda z: 6.09 - (z - 1.20)*.122
hat = yan_cizgi([(dumen_s(1.18), 1.18), (dumen_s(2.14), 2.14)], .4) + yan_cizgi([(5.66, 2.12), (6.40, 2.12)], .4)
nk = CrossSection()
for z_ in (1.45, 1.93):
    nk = nk + CrossSection.circle(.42, 16).translate([X(dumen_s(z_) - .02), Z(z_)])
hat = hat + nk.extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])
for k in (1, -1):
    kuyruk = kuyruk - (hat ^ yuz_dilim(k, yari - .28, yari + 1))
    for z_ in (1.45, 1.90):                     # ic yuzde eyleyici kaportalari
        y_ = YB*(ZA - Z(z_))/(ZA - ZT) - yari + .1
        kuyruk = kuyruk + (hull(ball((X(5.85), k*y_, Z(z_)), .2), ball((X(6.0), k*(y_ - .4), Z(z_)), .42),
                                ball((X(6.2), k*(y_ - .4), Z(z_)), .42), box([X(6.26), k*y_ - .2, Z(z_) - .2], [X(5.9), k*y_ + .2, Z(z_) + .2])))
    # kiris icine giren dil; alt yarida on uc 0.6 centikli (ters ya da donuk oturmaz)
    a, b = X(5.74), X(6.42)
    plan = cs([(b, -.6), (a - 1.5, -.6), (a - 1.5, 0), (a, 0), (a, .6), (b, .6)]).translate([0, k*YB])
    duz = cs([(b, -.6), (a, -.6), (a, .6), (b, .6)]).translate([0, k*YB])
    zm = ZS + 1.35
    dil = plan.extrude(zm + BOSLUK - ZS).translate([0, 0, ZS]) + duz.extrude(ZT + .3 - zm - BOSLUK).translate([0, 0, zm + BOSLUK])
    kuyruk = kuyruk + dil
    ust = ust - plan.offset(BOSLUK, JoinType.Miter, 3.0).extrude(zm - ZS + .1).translate([0, 0, ZS - .1])
    ust = ust - duz.offset(BOSLUK, JoinType.Miter, 3.0).extrude(ZT + .1 - zm).translate([0, 0, zm])
kuyruk = kuyruk ^ on_te

# ------------------------------------------------------------ pervane (2 palali, itici)
ZP = Z(1.20)
XP = X(3.83) - .2
gobek = union([cyl((XP, 0, ZP), (XP - 2.0, 0, ZP), 3.1, seg=64), cyl((XP - 2.0, 0, ZP), (XP - 3.6, 0, ZP), 3.1, 2.2, seg=64),
               cyl((XP - 3.6, 0, ZP), (XP - 5.0, 0, ZP), 2.2, 1.1, seg=64), cyl((XP - 5.0, 0, ZP), (XP - 5.8, 0, ZP), 1.1, .45, seg=32)])
RP = Z(.87)
k_ = RP/13.9
pala2 = [(y, z*k_) for y, z in [(-1.1, 1.5), (1.0, 1.5), (1.85, 4.6), (2.0, 8.5), (1.5, 12.1), (.55, 13.9),
                                (-.5, 13.7), (-1.25, 11.7), (-1.45, 8), (-1.25, 4.5)]]
pala = prism_yz([(y, z + ZP) for y, z in pala2], XP - 1.4, XP)
pala = pala.trim_by_plane(np.array([1.0, .26, 0])/np.hypot(1.0, .26), float((XP - .9)/np.hypot(1.0, .26)))
prop = gobek
for a in (65, 245):
    prop = prop + turn(pala, (1, 0, 0), a, (0, 0, ZP))
prop = prop - (cyl((XP - 1.9, 0, ZP), (XP - 1.6, 0, ZP), 3.55) - cyl((XP - 3, 0, ZP), (XP, 0, ZP), 2.8))


# ------------------------------------------------------------ inis takimlari
def cubuk(a, b, w):
    return cizgi([(X(a[0]), Z(a[1])), (X(b[0]), Z(b[1]))], w)


def levha(c, y, kalinlik):
    return c.extrude(kalinlik).rotate([90, 0, 0]).translate([0, y + kalinlik/2, 0])


TK = 1.6                        # ana dikme ve dingil
TKN, TW = 2.0, 2.2              # burun takimi ve ana teker kalinligi
RB, RA = 2.2, 2.4               # burun ve ana teker yaricapi (olcekten buyukce)
SB, SA = .83, 3.08              # tekerlek merkezleri (ana teker dengede kalsin diye biraz geride)
YA = 14.8                       # ana teker orta duzlemi
# burun takimi: tek dikme, makas
zb_ = ZBEL(.76)
c = (cizgi([(X(.76), zb_ + .2), (X(.76), zb_ - 1.3), (X(SB), RB)], 1.6)
     + cubuk((.79, .46), (.99, .34), .9) + cubuk((.99, .34), (.84, .20), .9)
     + cizgi([(X(.76) + .9, zb_ - .7), (X(.76) - 1.4, zb_ - .7)], 1.4))
c = c - CrossSection.square([60, 9]).translate([-60, zb_])
burun = levha(c + CrossSection.circle(RB, 48).translate([X(SB), RB]), 0, TKN)
jant = lambda x, z, r: (CrossSection.circle(r*.64, 40) - CrossSection.circle(r*.36, 32)).translate([x, z]) \
    + CrossSection.circle(.3, 16).translate([x, z])
for yuz in (-TKN/2 + .2, TKN/2 - .2):
    burun = burun - levha(jant(X(SB), RB, RB), yuz, .4)
# ana takim: karnin altinda tek parca yayli dikme (onden gorunus), ayri iki tekerlek
za_ = ZBEL(SA)
YD = YA - TW/2 - .15            # dingil omzu
kesit = cs([(-4.0, za_), (4.0, za_), (4.0, za_ - 1.5), (-4.0, za_ - 1.5)])
for k in (1, -1):
    kesit += cizgi([(k*2.8, za_ - .8), (k*7.0, za_ - 2.4), (k*(YD - 1.0), RA)], 1.6)
    kesit += cizgi([(k*(YD - 1.0), RA), (k*(YD - .9), RA)], 2.0)
kesit = kesit - CrossSection.square([60, 9]).translate([-30, za_])
ana = xf(kesit.extrude(TK), [[0, 0, 1, X(SA) - TK/2], [1, 0, 0, 0], [0, 1, 0, 0]])
tekerler = Manifold()
jant_dis = CrossSection.circle(1.85, 48) - CrossSection.circle(1.6, 48) + CrossSection.circle(.3, 20)
for a_ in range(5):                             # bijonlar
    jant_dis += CrossSection.circle(.2, 12).translate([.95*np.cos(a_*1.2566), .95*np.sin(a_*1.2566)])
for k in (1, -1):                               # dis yuz kapali, yuva ic yuzde kor
    t = levha(CrossSection.circle(RA, 56).translate([X(SA), RA]), k*YA, TW)
    tekerler += t - levha(jant_dis.translate([X(SA), RA]), k*(YA + TW/2 - .12), .24)

# ------------------------------------------------------------ parcalar ve gecmeler
UST, ALT, KSOL, KSAG, KUY, PER, BUR, ANA, TEK, PIM, TAB = (
    "1_govde_ust", "2_govde_alt", "3_kanat_sol", "4_kanat_sag", "5_kuyruk", "6_pervane", "7_burun_takimi",
    "8_ana_takim", "9_ana_tekerler", "10_pimler_sonda", "11_stand_tabani")
# takim dikmelerinin oturdugu duz yuzler (karin burada egimli)
alt = alt - box([X(SA) - TK/2 - .1, -4.15, 0], [X(SA) + TK/2 + .1, 4.15, za_]) \
    - box([X(.76) - 2.2, -1.1, 0], [X(.76) + 1.7, 1.1, zb_])
P = {UST: ust, ALT: alt, KSOL: dis, KSAG: dis_sag, KUY: kuyruk, PER: prop, BUR: burun,
     ANA: ana, TEK: tekerler, PIM: Manifold()}
G = []
pahli = dikdortgen


def kertik(a, b, n):
    """(+v,+w) kosesinden n x n centik: donuk oturmaz"""
    x, y = a/2, b/2
    return [(-x, -y), (x, -y), (x, y - n), (x - n, y - n), (x - n, y), (-x, y)]


class Kertikli(Gecme):
    """ic bukey kesit: hull yerine duz uzatma"""
    def _uzat(self, off, z0, z1):
        c = cs(self.poly)
        if off:
            c = c.offset(off, JoinType.Miter, 4.0)
        return c.extrude(z1 - z0).translate([0, 0, z0])

    def pim_m(self):
        d = self.derin
        return xf(self._uzat(0, -self.kok, d - self.uc) + self._uzat(-.2, d - self.uc - .01, d), self._M())

    def soket_m(self):
        d, p = self.derin, self.pah
        return xf(self._uzat(BOSLUK, -self.kok - .2, d + .25) + self._uzat(BOSLUK + p, -.01, p/2)
                  + self._uzat(BOSLUK + p/2, p/2 - .01, p), self._M())


def ayna(poly):
    return [(-a, b) for a, b in poly][::-1]


def serbest_pim(ad, o, u, v, poly, derin, a, b, tur=Kertikli):
    u = np.array(u, float); v = np.array(v, float)
    G.append(tur(ad + " (1)", o, u, v, poly, derin, [PIM], [a], kok=0.0, uc=.35))
    G.append(tur(ad + " (2)", o, -u, -v, ayna(poly), derin, [PIM], [b], kok=0.0, uc=.35))


serbest_pim("on kama", (X(1.62), 0, ZS), (0, 0, 1), (1, 0, 0), kertik(2.0, 3.4, .7), 2.0, UST, ALT)
serbest_pim("arka kama", (X(2.25), 0, ZS), (0, 0, 1), (1, 0, 0), kertik(4.4, 1.6, .6), 2.0, UST, ALT)
serbest_pim("pervane mili", (XP + .1, 0, ZP), (1, 0, 0), (0, 1, 0), kertik(2.5, 2.5, .8), 2.8, UST, PER)
# kanat pimleri: solda iki pim, sagda tek genis kertikli pim (karsi tarafa ve ters takilmaz)
for k, yad, part, pimler in ((1, "sol", KSOL, ((2.2, 4.4), (5.3, 6.8))), (-1, "sag", KSAG, ((2.4, 6.6),))):
    for n, (a0, a1) in enumerate(pimler):
        xc = X(2.50) - (a0 + a1)/2
        ad_, o_ = f"kanat pimi {yad} {n + 1}", (xc, k*(YK - (ZS + .75 - ZC)*TAN), ZS + .75)
        tur, kesit_ = (Gecme, dikdortgen(a1 - a0, 1.5)) if k > 0 else (Kertikli, kertik(a1 - a0, 1.5, .7))
        G.append(tur(ad_, o_, (0, k, 0), (1, 0, 0), kesit_, 2.6, [UST], [part], pah=.2))
G.append(Gecme("burun takimi", (X(.76), 0, zb_), (0, 0, 1), (1, 0, 0), pahli(2.4, 2.0, 1.4), 2.8, [BUR], [ALT], kok=.7))
G.append(Gecme("ana takim", (X(SA), 0, za_), (0, 0, 1), (0, 1, 0), dikdortgen(6.0, 1.5), 2.4, [ANA], [ALT], kok=.8))
for k, yad in ((1, "sol"), (-1, "sag")):
    G.append(Gecme(f"teker {yad}", (X(SA), k*YD, RA), (0, k, 0), (1, 0, 0), dikdortgen(1.5, 1.5), 1.45,
                   [ANA], [TEK], kok=.3, uc=.3, pah=.1))


def merkez(m):
    T = tris(m)
    v = np.einsum('ij,ij->i', T[:, 0], np.cross(T[:, 1], T[:, 2]))/6
    return (T.sum(1)/4*v[:, None]).sum(0), v.sum()


top = [merkez(m) for m in P.values() if not m.is_empty()]
CG = sum(a for a, _ in top)/sum(b for _, b in top)
XT = float(np.clip(CG[0], X(2.9), X(2.0)))
ZEM = 0.6
ZT0 = ZEM
P[TAB] = taban("BAYRAKTAR TB2", 88, 52, 8.0).translate([XT, 0, ZT0])
for s_, y_, r_, w_ in ((SB, 0, RB, TKN), (SA, YA, RA, TW), (SA, -YA, RA, TW)):
    h = float(np.sqrt(r_*r_ - (r_ - ZEM)**2)) + BOSLUK
    P[TAB] -= box([X(s_) - h, y_ - w_/2 - .15, 0], [X(s_) + h, y_ + w_/2 + .15, ZT0 + 5])

# pitot sondasi: burundaki yuvaya giren ayri cubuk
ZSN = Z(.75)
SONDA = [(v + .15, -w) for v, w in pahli(1.5, 1.5, 1.0)][::-1]
G.append(Gecme("burun sondasi", (0, 0, ZSN), (-1, 0, 0), (0, 1, 0), SONDA, 3.0, [PIM], [ALT], kok=0.0, uc=.3, pah=0.0))
P[PIM] = P[PIM] + prism_xz([(0, ZSN - .6), (13.5, ZSN - .6), (13.5, ZSN + .6), (0, ZSN + .6)], -.6, .6)
P[PIM] = P[PIM] + prism_xz([(8.0, ZSN), (9.4, ZSN), (8.7, ZSN + 1.7), (7.8, ZSN + 1.7)], -.6, .6)
gecmeleri_uygula(P, G)

# ------------------------------------------------------------ renkler
GRI, KOYU, KIRMIZI, BEYAZ, SIYAH, CAM, METAL, TABAN = "gri", "koyu", "kirmizi", "beyaz", "siyah", "cam", "gumus", "antrasit"
renkler = {GRI: (0.37, 0.38, 0.40), KOYU: (0.05, 0.055, 0.065), KIRMIZI: (0.55, 0.012, 0.012), BEYAZ: (0.85, 0.85, 0.85),
           SIYAH: (0.012, 0.012, 0.012), CAM: (0.015, 0.03, 0.06), METAL: (0.24, 0.25, 0.27), TABAN: (0.06, 0.065, 0.075)}

ayna_y = lambda m: m.mirror([0, 1, 0])


# motor kaportasi kokardi: yalniz kaportanin yan yuzu (kirise ve sirta tasmaz)
yk = lambda r: CrossSection.circle(r, 48).translate([X(3.55), Z(1.285)]).extrude(20).rotate([90, 0, 0]).translate([0, 20 + 2.6, 0]) \
    ^ box([-999, 2.6, ZT + .02], [999, 6.6, 99])
g1, g2, g3 = yk(.35), yk(.7) - yk(.35), yk(1.1) - yk(.7)
# kirislerde iki kirmizi bant ve yazilar
kutu_y = box([-999, YB - 4, 0], [999, YB + 4, 40]) + box([-999, -YB - 4, 0], [999, -YB + 4, 40])
bant = union([box([X(s + .08), -30, 0], [X(s), 30, 40]) for s in (3.72, 4.42)]) ^ kutu_y


def boya_yazi(k):
    """k=+1 sol: disaridan bakinca yazi -X yonunde akar"""
    out = CrossSection()
    for metin, s_, z_, en_, boy in (("D\u0130KKAT PERVANE", 4.11, ZS + 1.95, 8.6, 1.0),
                                    ("DANGER PROPELLER", 4.11, ZS + .75, 8.6, .95),
                                    ("BAYRAKTAR TB2", 4.95, ZS + 1.35, 11.0, 1.3)):
        c, en = yazi(metin, boy, .08)
        o = min(1.0, en_/en)
        c = c.scale([o, 1]).translate([-en*o/2, -boy/2])
        out = out + (c.mirror([1, 0]) if k > 0 else c).translate([X(s_), z_])
    d = 1.0     # yalniz dis yan yuz
    return out.extrude(5 - d).rotate([90, 0, 0]).translate([0, k*(YB + d) + (5 - d if k > 0 else 0), 0])


ikaz = boya_yazi(1) + boya_yazi(-1)


def fin_boya(k):
    dil = yuz_dilim(k, yari - .35, yari + .6)
    cx, cz = X(5.86), Z(1.80)
    w, h = 3.3, 2.3
    fl = CrossSection.square([w, h]).translate([cx - w/2, cz - h/2])
    # iki yanda da hilal buruna, yildiz kuyruga bakar
    ay = CrossSection.circle(.75, 40).translate([cx + .35, cz]) - CrossSection.circle(.60, 40).translate([cx + .14, cz])
    yz_ = [(cx - .65 + .42*(1 if i % 2 == 0 else .42)*np.cos(np.radians(36*i)),
            cz + .42*(1 if i % 2 == 0 else .42)*np.sin(np.radians(36*i))) for i in range(10)]
    ay = ay + cs(yz_)
    pr = lambda c: c.extrude(60).rotate([90, 0, 0]).translate([0, 30, 0]) ^ dil
    return pr(ay), pr(fl), nk.extrude(80).rotate([90, 0, 0]).translate([0, 40, 0]) ^ dil


fa, ff, fn = fin_boya(1)
sa, sf, sn = fin_boya(-1)
lens = mercek(.3)
disk = lambda s, y, r, k: levha(CrossSection.circle(r, 48).translate([X(s), r if k is None else k]), y, 9)
lastik = lambda s, y, r, ic=None: levha(CrossSection.circle(r + .1, 48).translate([X(s), r])
                                        - CrossSection.circle(ic or r*.64, 40).translate([X(s), r]), y, 4)
uclar = TUM - cyl((XP - 9, 0, ZP), (XP + 1, 0, ZP), RP - 1.6, seg=64)
boya = {
    UST: [(GRI, None), (SIYAH, agiz), (BEYAZ, g2), (KIRMIZI, g1 + g3 + ayna_y(g1 + g3) + bant + ikaz), (BEYAZ, ayna_y(g2))],
    ALT: [(GRI, None), (CAM, lens), (KOYU, egz ^ box([-999, -9, 0], [999, 9, Z(.74)]))],
    KSOL: [(GRI, None)],
    KSAG: [(GRI, None)],
    KUY: [(GRI, None), (BEYAZ, fa + sa), (KIRMIZI, ff + sf), (KOYU, fn + sn)],
    PER: [(KOYU, None), (BEYAZ, uclar), (METAL, cyl((XP - 9, 0, ZP), (XP + 1, 0, ZP), 3.15, seg=64))],
    BUR: [(METAL, None), (SIYAH, lastik(SB, 0, RB))],
    ANA: [(METAL, None)],
    TEK: [(METAL, None), (SIYAH, lastik(SA, YA, RA, 1.85) + lastik(SA, -YA, RA, 1.85))],
    PIM: [(METAL, None)],
    TAB: [(TABAN, None), (BEYAZ, box([XT - 60, -40, ZT0 - 7.9], [XT + 60, -26.02, ZT0 - .4]))],
}
# yuva icleri govde renginde kalsin
for g_ in G:
    ic = xf(hull(g_._dilim(-g_.kok - .5, BOSLUK + .35), g_._dilim(g_.derin + .6, BOSLUK + .35)), g_._M())
    for k_ in g_.soket:
        boya[k_].insert(1, (boya[k_][0][0], ic))

# ------------------------------------------------------------ baski yonleri (montaj -> tabla)
Rx, Ry = (lambda a: rot((1, 0, 0), a)), (lambda a: rot((0, 1, 0), a))
TE_ACI = np.degrees(np.arctan2(X(s_te(ZA)) - X(s_te(ZT)), ZA - ZT))       # firar kenari yatikligi
orient = {UST: I, ALT: Rx(180), KSOL: Rx(90 - DIH), KSAG: Rx(DIH - 90), KUY: Ry(-90) @ Ry(-TE_ACI), PER: Ry(90), BUR: Rx(90),
          ANA: Ry(90), TEK: [Rx(90), Rx(-90)],         # y sirasiyla: dis yuzler tablada
          PIM: [I, Ry(-90), Ry(-90), Rx(90)],      # x sirasiyla: mil, arka kama, on kama, sonda
          TAB: I}
sira = [ALT, PIM, UST, PER, KUY, KSOL, KSAG, BUR, ANA, TEK, TAB]
ix = {g.ad: i for i, g in enumerate(G)}
kesitler = [("on kama", ix["on kama (1)"], (0, 1, 0)), ("arka kama", ix["arka kama (1)"], (0, 1, 0)),
            ("kanat pimi", ix["kanat pimi sol 1"], (1, 0, 0)), ("pervane mili", ix["pervane mili (1)"], (0, 1, 0)),
            ("burun takımı", ix["burun takimi"], (0, 1, 0)), ("ana takım", ix["ana takim"], (1, 0, 0)),
            ("teker", ix["teker sol"], (1, 0, 0)), ("sonda", ix["burun sondasi"], (0, 0, 1))]
patlat = {UST: [0, 0, 20], ALT: [0, 0, -2], KSOL: [0, 30, 20], KSAG: [0, -30, 20], KUY: [-10, 0, 46], PER: [-18, 0, 26],
          BUR: [6, 0, -20], ANA: [0, 0, -18], TEK: [0, 0, -30], PIM: [0, 0, 9], TAB: [0, 0, -46]}

if __name__ == "__main__":
    kok = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print(f"agirlik merkezi s={-CG[0]/S:.2f} m (burun tekeri {SB}, ana teker {SA}); firar acisi {TE_ACI:.1f}")
    aktar(kok, dict(model="tb2", parts=P, orient=orient, boyalar=boya, renkler=renkler, gecmeler=G, sira=sira,
                    ters=[], kesitler=kesitler, patlat=patlat,
                    gorunum=dict(ad="tb2", merkez=[-46.0, 0.0, 14.0], boy=175.0, egim=0,
                                 stand=[TAB], dosya="0_tb2_tamami")))
