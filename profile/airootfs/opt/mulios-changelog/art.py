"""Hand-drawn scenes for the MuliOS Welcome app. Every scene paints into a 700x700 box."""

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor,
    QFont,
    QFontDatabase,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
)

INK = QColor("#0b1730")
DEEP = QColor("#060d1e")
TIDE = QColor("#18489c")
SKY = QColor("#339bc8")
MIST = QColor("#9cc3dc")
FROST = QColor("#eef4fa")
PANE = QColor("#161c28")
BAR = QColor("#0f141e")

SERIF = "Bitter"
SANS = "DM Sans"

SIZE = 700


def alpha(color, a):
    c = QColor(color)
    c.setAlpha(a)
    return c


def stroke(p, color, width=1.5):
    pen = QPen(QColor(color), width)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    p.setPen(pen)
    p.setBrush(Qt.NoBrush)


def fill(p, color):
    p.setPen(Qt.NoPen)
    p.setBrush(QColor(color))


def box(p, x, y, w, h, r, color=None, line=None, lw=1.5):
    if color is None:
        p.setBrush(Qt.NoBrush)
    else:
        p.setBrush(QColor(color))
    if line is None:
        p.setPen(Qt.NoPen)
    else:
        p.setPen(QPen(QColor(line), lw))
    p.drawRoundedRect(QRectF(x, y, w, h), r, r)


def text(p, x, y, w, h, s, size, color, serif=False, bold=False,
         align=Qt.AlignLeft | Qt.AlignVCenter, mono=False):
    if mono:
        font = QFontDatabase.systemFont(QFontDatabase.FixedFont)
    else:
        font = QFont(SERIF if serif else SANS)
    font.setPixelSize(size)
    font.setWeight(QFont.Bold if bold else QFont.Normal)
    p.setFont(font)
    p.setPen(QColor(color))
    p.drawText(QRectF(x, y, w, h), int(align), s)


def centered(p, y, h, s, size, color, **kw):
    text(p, 0, y, SIZE, h, s, size, color, align=Qt.AlignCenter, **kw)


def arcs(p, cx, cy, start, step, count, color):
    stroke(p, color, 1.4)
    for i in range(count):
        r = start + i * step
        p.drawEllipse(QPointF(cx, cy), r, r)


def window(p, x, y, w, h, title):
    for i in range(6):
        box(p, x - i, y - i + 10, w + 2 * i, h + 2 * i, 12 + i, alpha("#000000", 10))
    box(p, x, y, w, h, 10, PANE)
    path = QPainterPath()
    path.addRoundedRect(QRectF(x, y, w, h), 10, 10)
    p.save()
    p.setClipPath(path)
    p.fillRect(QRectF(x, y, w, 34), BAR)
    p.restore()
    for i, c in enumerate(["#3a4558", "#3a4558", "#3a4558"]):
        fill(p, c)
        p.drawEllipse(QPointF(x + 18 + i * 16, y + 17), 4.5, 4.5)
    text(p, x, y, w, 34, title, 13, MIST, align=Qt.AlignCenter)


# ---------------------------------------------------------------- glyphs

def glyph(p, kind, cx, cy, color):
    stroke(p, color, 2.2)
    if kind == "Gaming":
        p.drawRoundedRect(QRectF(cx - 20, cy - 11, 40, 24), 10, 10)
        p.drawLine(QPointF(cx - 11, cy - 4), QPointF(cx - 11, cy + 6))
        p.drawLine(QPointF(cx - 16, cy + 1), QPointF(cx - 6, cy + 1))
        fill(p, color)
        p.drawEllipse(QPointF(cx + 8, cy + 4), 2.6, 2.6)
        p.drawEllipse(QPointF(cx + 14, cy - 2), 2.6, 2.6)
    elif kind == "Code":
        p.drawPolyline([QPointF(cx - 8, cy - 11), QPointF(cx - 19, cy), QPointF(cx - 8, cy + 11)])
        p.drawPolyline([QPointF(cx + 8, cy - 11), QPointF(cx + 19, cy), QPointF(cx + 8, cy + 11)])
        p.drawLine(QPointF(cx + 3, cy - 13), QPointF(cx - 3, cy + 13))
    elif kind == "AI":
        pts = [QPointF(cx, cy - 13), QPointF(cx - 15, cy + 10), QPointF(cx + 15, cy + 10)]
        p.drawPolygon(pts)
        fill(p, color)
        for pt in pts:
            p.drawEllipse(pt, 4.2, 4.2)
    elif kind == "Study":
        p.drawPolygon([
            QPointF(cx - 20, cy - 11), QPointF(cx, cy - 5), QPointF(cx + 20, cy - 11),
            QPointF(cx + 20, cy + 12), QPointF(cx, cy + 18), QPointF(cx - 20, cy + 12),
        ])
        p.drawLine(QPointF(cx, cy - 5), QPointF(cx, cy + 18))
    elif kind == "Privacy":
        p.drawRoundedRect(QRectF(cx - 13, cy - 2, 26, 19), 4, 4)
        path = QPainterPath()
        path.arcMoveTo(QRectF(cx - 8, cy - 17, 16, 24), 0)
        path.arcTo(QRectF(cx - 8, cy - 17, 16, 24), 0, 180)
        p.drawPath(path)
    elif kind == "Casual":
        p.drawEllipse(QPointF(cx, cy), 17, 17)
        fill(p, color)
        p.drawEllipse(QPointF(cx - 6, cy - 4), 2.2, 2.2)
        p.drawEllipse(QPointF(cx + 6, cy - 4), 2.2, 2.2)
        stroke(p, color, 2.2)
        path = QPainterPath()
        path.arcMoveTo(QRectF(cx - 8, cy - 5, 16, 14), 200)
        path.arcTo(QRectF(cx - 8, cy - 5, 16, 14), 200, 140)
        p.drawPath(path)


# ---------------------------------------------------------------- scenes

def welcome(p, logo):
    arcs(p, 350, 290, 160, 52, 5, alpha(SKY, 55))
    p.drawPixmap(QRectF(205, 145, 290, 290), logo, QRectF(logo.rect()))
    centered(p, 470, 80, "26.12.06", 66, "#ffffff", serif=True, bold=True)
    centered(p, 552, 30, "stable release", 19, MIST)


def installer(p, logo):
    x, y, w, h = 50, 100, 600, 440
    window(p, x, y, w, h, "MuliOS Installer")
    steps = ["Welcome", "Language", "Keyboard", "Network", "Disk", "Account",
             "Desktop", "Packages", "Profile", "Summary", "Install"]
    for i, s in enumerate(steps):
        on = s == "Profile"
        text(p, x + 26, y + 54 + i * 31, 120, 24, s, 13, SKY if on else "#7d8aa0", bold=on)
    p.fillRect(QRectF(x + 160, y + 52, 1, h - 90), alpha("#ffffff", 22))

    text(p, x + 190, y + 50, 380, 40, "Pick a profile", 24, "#ffffff", serif=True, bold=True)
    names = ["Gaming", "Code", "AI", "Study", "Privacy", "Casual"]
    tw, th, gap = 116, 100, 12
    for i, n in enumerate(names):
        col, row = i % 3, i // 3
        tx = x + 190 + col * (tw + gap)
        ty = y + 112 + row * (th + gap)
        on = n == "Code"
        box(p, tx, ty, tw, th, 8, alpha(SKY, 38) if on else "#1d2433",
            SKY if on else "#2a3347", 1.6 if on else 1)
        glyph(p, n, tx + tw / 2, ty + 38, SKY if on else "#8a97ad")
        text(p, tx, ty + 66, tw, 24, n, 14, "#ffffff" if on else "#aab4c6",
             align=Qt.AlignCenter, bold=on)
    box(p, x + 190, y + h - 62, 76, 34, 6, None, "#2f394e")
    text(p, x + 190, y + h - 62, 76, 34, "Back", 13, "#aab4c6", align=Qt.AlignCenter)
    box(p, x + w - 110, y + h - 62, 86, 34, 6, SKY)
    text(p, x + w - 110, y + h - 62, 86, 34, "Next", 13, "#ffffff", align=Qt.AlignCenter, bold=True)

    p.drawPixmap(QRectF(x + 20, y + h + 24, 34, 34), logo, QRectF(logo.rect()))
    text(p, x + 66, y + h + 24, 460, 34, "Rewritten from the inside. Same six profiles.", 15, MIST)


def update(p, logo):
    nodes = [(125, "Verify", "checks the Git source"),
             (350, "Back up", "saves a copy first"),
             (575, "Apply", "installs the update")]
    for i in range(2):
        a, b = nodes[i][0] + 62, nodes[i + 1][0] - 62
        stroke(p, alpha(MIST, 130), 1.6)
        p.drawLine(QPointF(a, 140), QPointF(b, 140))
        p.drawLine(QPointF(b - 9, 133), QPointF(b, 140))
        p.drawLine(QPointF(b - 9, 147), QPointF(b, 140))
    for i, (cx, name, sub) in enumerate(nodes):
        fill(p, TIDE)
        p.drawEllipse(QPointF(cx, 140), 50, 50)
        stroke(p, alpha(SKY, 160), 1.6)
        p.drawEllipse(QPointF(cx, 140), 58, 58)
        stroke(p, "#ffffff", 3)
        if i == 0:  # shield with a tick
            path = QPainterPath()
            path.moveTo(cx, 116)
            path.lineTo(cx + 20, 123)
            path.lineTo(cx + 20, 142)
            path.quadTo(cx + 18, 156, cx, 164)
            path.quadTo(cx - 18, 156, cx - 20, 142)
            path.lineTo(cx - 20, 123)
            path.closeSubpath()
            p.drawPath(path)
            p.drawPolyline([QPointF(cx - 8, 140), QPointF(cx - 2, 147), QPointF(cx + 9, 133)])
        elif i == 1:  # stack of discs
            for k in range(3):
                p.drawEllipse(QRectF(cx - 20, 120 + k * 12, 40, 14))
        else:  # arrow into tray
            p.drawLine(QPointF(cx, 120), QPointF(cx, 148))
            p.drawPolyline([QPointF(cx - 10, 138), QPointF(cx, 149), QPointF(cx + 10, 138)])
            p.drawPolyline([QPointF(cx - 20, 150), QPointF(cx - 20, 162), QPointF(cx + 20, 162), QPointF(cx + 20, 150)])
        text(p, cx - 100, 208, 200, 30, name, 22, "#ffffff", serif=True, bold=True, align=Qt.AlignCenter)
        text(p, cx - 100, 238, 200, 24, sub, 14, MIST, align=Qt.AlignCenter)

    x, y, w, h = 50, 320, 600, 290
    box(p, x, y, w, h, 10, DEEP, "#22304d")
    for i in range(3):
        fill(p, "#26334e")
        p.drawEllipse(QPointF(x + 20 + i * 15, y + 18), 4, 4)
    lines = [("$ mupdate", ""),
             ("verify", "source matches repository"),
             ("backup", "snapshot saved"),
             ("protect", "system paths locked"),
             ("apply", "update installed"),
             ("self", "MUpdate is current")]
    for i, (k, v) in enumerate(lines):
        ly = y + 46 + i * 36
        text(p, x + 28, ly, 90, 28, k, 15, SKY if i else "#ffffff", mono=True)
        text(p, x + 120, ly, 440, 28, v, 15, "#d5deea", mono=True)


def look(p, logo):
    # login screen, behind
    sx, sy, sw, sh = 300, 90, 360, 260
    g = QLinearGradient(sx, sy, sx + sw, sy + sh)
    g.setColorAt(0, TIDE)
    g.setColorAt(1, SKY)
    path = QPainterPath()
    path.addRoundedRect(QRectF(sx, sy, sw, sh), 14, 14)
    p.fillPath(path, g)
    fill(p, alpha("#ffffff", 230))
    p.drawEllipse(QPointF(sx + sw / 2, sy + 96), 30, 30)
    p.drawPixmap(QRectF(sx + sw / 2 - 20, sy + 76, 40, 40), logo, QRectF(logo.rect()))
    box(p, sx + 90, sy + 150, 180, 32, 6, alpha("#ffffff", 70))
    text(p, sx + 90, sy + 150, 180, 32, "Password", 13, "#ffffff", align=Qt.AlignCenter)
    box(p, sx + 90, sy + 194, 180, 32, 6, "#ffffff")
    text(p, sx + 90, sy + 194, 180, 32, "Log in", 13, TIDE, align=Qt.AlignCenter, bold=True)
    text(p, sx, sy + sh + 8, sw, 24, "Login screen", 14, MIST, align=Qt.AlignRight | Qt.AlignVCenter)

    # boot splash, in front
    bx, by, bw, bh = 40, 220, 340, 250
    for i in range(7):
        box(p, bx - i, by - i + 12, bw + 2 * i, bh + 2 * i, 14 + i, alpha("#000000", 12))
    box(p, bx, by, bw, bh, 14, DEEP, "#22304d")
    p.drawPixmap(QRectF(bx + bw / 2 - 48, by + 52, 96, 96), logo, QRectF(logo.rect()))
    box(p, bx + 100, by + 178, 140, 5, 2.5, "#22304d")
    box(p, bx + 100, by + 178, 88, 5, 2.5, SKY)
    text(p, bx, by + bh + 8, bw, 24, "Boot splash", 14, MIST)

    text(p, 50, 560, 200, 24, "Theme variants", 14, MIST)
    for i, c in enumerate([INK, TIDE, SKY, MIST, FROST]):
        fill(p, c)
        p.setPen(QPen(alpha("#ffffff", 70), 1.2))
        p.drawEllipse(QPointF(70 + i * 46, 612), 17, 17)


def taskmanager(p, logo):
    x, y, w, h = 50, 80, 600, 400
    window(p, x, y, w, h, "Task Manager")
    # cpu graph
    gx, gy, gw, gh = x + 24, y + 58, 340, 140
    box(p, gx, gy, gw, gh, 8, "#1d2433")
    for i in range(1, 4):
        p.fillRect(QRectF(gx + 10, gy + i * gh / 4, gw - 20, 1), alpha("#ffffff", 14))
    ys = [0.7, 0.62, 0.66, 0.45, 0.5, 0.3, 0.42, 0.25, 0.38, 0.52, 0.3, 0.22, 0.35, 0.28]
    pts = [QPointF(gx + 10 + i * (gw - 20) / (len(ys) - 1), gy + 14 + v * (gh - 28)) for i, v in enumerate(ys)]
    area = QPainterPath()
    area.moveTo(pts[0].x(), gy + gh - 14)
    for pt in pts:
        area.lineTo(pt)
    area.lineTo(pts[-1].x(), gy + gh - 14)
    area.closeSubpath()
    grad = QLinearGradient(0, gy, 0, gy + gh)
    grad.setColorAt(0, alpha(SKY, 90))
    grad.setColorAt(1, alpha(SKY, 0))
    p.fillPath(area, grad)
    stroke(p, SKY, 2.4)
    p.drawPolyline(pts)
    text(p, gx + 14, gy + 8, 120, 20, "Processor", 12, "#8a97ad")

    # meters
    mx = x + 388
    for i, (n, v) in enumerate([("Memory", 0.62), ("Disk", 0.28), ("Network", 0.4)]):
        my = gy + 6 + i * 46
        text(p, mx, my, 160, 18, n, 12, "#8a97ad")
        box(p, mx, my + 24, 188, 6, 3, "#2a3347")
        box(p, mx, my + 24, 188 * v, 6, 3, SKY if i != 2 else MIST)

    # process rows
    ty = y + 226
    procs = [("plasmashell", 0.55), ("kwin_wayland", 0.4), ("mupdate", 0.18), ("taskmanager", 0.1)]
    for i, (n, v) in enumerate(procs):
        ry = ty + i * 36
        if i % 2 == 0:
            box(p, x + 14, ry, w - 28, 32, 6, "#1b2230")
        text(p, x + 30, ry, 220, 32, n, 13, "#d5deea")
        box(p, x + 300, ry + 13, 240, 6, 3, "#2a3347")
        box(p, x + 300, ry + 13, 240 * v, 6, 3, TIDE if i else SKY)

    # launcher
    ly = y + h + 50
    g = QLinearGradient(x, ly, x + 70, ly + 70)
    g.setColorAt(0, SKY)
    g.setColorAt(1, TIDE)
    path = QPainterPath()
    path.addRoundedRect(QRectF(x, ly, 72, 72), 16, 16)
    p.fillPath(path, g)
    stroke(p, "#ffffff", 3)
    p.drawPolyline([QPointF(x + 16, ly + 46), QPointF(x + 28, ly + 32), QPointF(x + 38, ly + 40), QPointF(x + 56, ly + 20)])
    p.drawLine(QPointF(x + 16, ly + 56), QPointF(x + 56, ly + 56))
    text(p, x + 94, ly + 6, 420, 32, "Task Manager", 22, "#ffffff", serif=True, bold=True)
    text(p, x + 94, ly + 38, 480, 28, "Has its own launcher in the app menu", 15, MIST)


def kernel(p, logo):
    items = [("GRUB", "boot menu"),
             ("linux-mulios", "the system kernel"),
             ("initramfs", "built by mkinitcpio"),
             ("Plymouth", "splash starts here"),
             ("SDDM", "login screen")]
    pw, ph, dx, dy = 250, 62, 92, 98
    x0, y0 = 40, 60
    for i in range(len(items) - 1):
        x = x0 + i * dx
        y = y0 + i * dy
        stroke(p, alpha(MIST, 140), 1.8)
        path = QPainterPath()
        path.moveTo(x + 34, y + ph)
        path.lineTo(x + 34, y + dy + ph / 2)
        path.lineTo(x + dx, y + dy + ph / 2)
        p.drawPath(path)
    for i, (n, sub) in enumerate(items):
        x = x0 + i * dx
        y = y0 + i * dy
        hot = i == 1
        box(p, x, y, pw, ph, 10, SKY if hot else alpha(TIDE, 200), None if hot else alpha(SKY, 120), 1.2)
        text(p, x + 20, y + 6, pw - 30, 30, n, 19, "#ffffff", serif=True, bold=True)
        text(p, x + 20, y + 33, pw - 30, 22, sub, 13, "#ffffff" if hot else MIST)
    # automatic checks
    cx, cy = 50, 600
    fill(p, TIDE)
    p.drawEllipse(QPointF(cx + 16, cy + 16), 16, 16)
    stroke(p, "#ffffff", 2.6)
    p.drawPolyline([QPointF(cx + 8, cy + 16), QPointF(cx + 14, cy + 22), QPointF(cx + 25, cy + 10)])
    text(p, cx + 44, cy, 520, 32, "Every change is checked before it is built.", 15, MIST)


def ready(p, logo):
    arcs(p, 350, 330, 130, 60, 5, alpha(SKY, 50))
    p.drawPixmap(QRectF(235, 215, 230, 230), logo, QRectF(logo.rect()))
    centered(p, 520, 50, "People change, your OS too.", 28, "#ffffff", serif=True, bold=True)


SCENES = {f.__name__: f for f in (welcome, installer, update, look, taskmanager, kernel, ready)}
