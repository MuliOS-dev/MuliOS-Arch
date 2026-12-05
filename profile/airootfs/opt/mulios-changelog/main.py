#!/usr/bin/env python3

import subprocess
import sys
from pathlib import Path

from PySide6.QtCore import QEasingCurve, QRectF, Qt, QVariantAnimation
from PySide6.QtGui import (
    QColor,
    QFontDatabase,
    QKeySequence,
    QPainter,
    QPainterPath,
    QPixmap,
    QShortcut,
)
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

import art
from steps import STEPS

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"

VERSION = "26.12.06 stable"
PANEL_X = 470

CLEANUP_SCRIPT = """
sleep 1
rm -rf /opt/mulios-changelog
rm -f /usr/share/applications/mulios-changelog.desktop
rm -f /home/liveuser/Desktop/mulios-welcome.desktop
rm -f /etc/xdg/autostart/mulios-welcome.desktop
"""

STYLE = f"""
QLabel#Title {{
    font-family: "Bitter";
    font-size: 34px;
    font-weight: 700;
    color: #0b1730;
}}
QLabel#Body {{
    font-family: "DM Sans";
    font-size: 16px;
    color: #3a4a63;
}}
QLabel#Version {{
    font-family: "DM Sans";
    font-size: 14px;
    font-weight: 600;
    color: #18489c;
}}
QPushButton {{
    font-family: "DM Sans";
    font-size: 15px;
    font-weight: 600;
    border: none;
    border-radius: 6px;
    padding: 12px 28px;
}}
QPushButton#Next {{
    background: #18489c;
    color: #ffffff;
}}
QPushButton#Next:hover {{
    background: #1f58bd;
}}
QPushButton#Back {{
    background: transparent;
    color: #3a4a63;
}}
QPushButton#Back:hover {{
    color: #0b1730;
}}
QPushButton#Back:disabled {{
    color: #b4c1d1;
}}
"""


def load_fonts():
    for name in ("DMSans.ttf", "Bitter.ttf"):
        font_id = QFontDatabase.addApplicationFont(str(ASSETS / "fonts" / name))
        if font_id < 0:
            raise RuntimeError(f"cannot load font {name}")


class Progress(QWidget):
    def __init__(self, count):
        super().__init__()
        self.count = count
        self.index = 0
        self.setFixedHeight(10)

    def set_index(self, index):
        self.index = index
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        x = 0
        for i in range(self.count):
            width = 40 if i == self.index else 18
            color = "#18489c" if i == self.index else ("#339bc8" if i < self.index else "#c5d2e0")
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(color))
            p.drawRoundedRect(QRectF(x, 3, width, 4), 2, 2)
            x += width + 6


class Stage(QWidget):
    """Paints the page background, the curved dark panel and the current scene."""

    def __init__(self, logo):
        super().__init__()
        self.logo = logo
        self.scene = None
        self.t = 1.0
        self.anim = QVariantAnimation(self)
        self.anim.setDuration(380)
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(1.0)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)
        self.anim.valueChanged.connect(self._tick)

    def _tick(self, value):
        self.t = value
        self.update()

    def show_scene(self, name):
        self.scene = art.SCENES[name]
        self.anim.stop()
        self.anim.start()

    def paintEvent(self, event):
        w, h = self.width(), self.height()
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setRenderHint(QPainter.SmoothPixmapTransform)
        p.setRenderHint(QPainter.TextAntialiasing)
        p.fillRect(self.rect(), art.FROST)

        panel = QPainterPath()
        panel.moveTo(PANEL_X + 30, 0)
        panel.lineTo(w, 0)
        panel.lineTo(w, h)
        panel.lineTo(PANEL_X + 30, h)
        panel.cubicTo(PANEL_X + 100, h * 0.68, PANEL_X - 40, h * 0.34, PANEL_X + 30, 0)
        p.fillPath(panel, art.INK)

        if self.scene is None:
            return
        p.setClipPath(panel)
        area_x = PANEL_X + 60
        side = min(w - area_x - 20, h - 20)
        scale = side / art.SIZE
        left = area_x + (w - area_x - side) / 2
        top = (h - side) / 2
        p.translate(left + (1 - self.t) * 36 * scale, top)
        p.scale(scale, scale)
        p.setOpacity(self.t)
        self.scene(p, self.logo)


class Welcome(QWidget):
    def __init__(self):
        super().__init__()
        self.index = 0

        self.setWindowTitle("MuliOS Welcome")
        self.resize(1120, 700)
        self.setMinimumSize(900, 600)
        self.setStyleSheet(STYLE)

        self.logo_dark = QPixmap(str(ASSETS / "logo.png"))
        logo_light = QPixmap(str(ASSETS / "logo_onink.png"))
        if self.logo_dark.isNull() or logo_light.isNull():
            raise RuntimeError("logo files missing in assets/")

        self.stage = Stage(logo_light)
        self.stage.setParent(self)

        column = QWidget(self)
        column.setFixedWidth(PANEL_X)
        self.column = column
        layout = QVBoxLayout(column)
        layout.setContentsMargins(56, 44, 20, 44)
        layout.setSpacing(0)

        brand = QHBoxLayout()
        brand.setSpacing(12)
        mark = QLabel()
        mark.setPixmap(self.logo_dark.scaled(34, 34, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        version = QLabel(VERSION)
        version.setObjectName("Version")
        brand.addWidget(mark)
        brand.addWidget(version)
        brand.addStretch()
        layout.addLayout(brand)

        layout.addStretch(3)

        self.title = QLabel()
        self.title.setObjectName("Title")
        self.title.setWordWrap(True)
        layout.addWidget(self.title)
        layout.addSpacing(18)

        self.body = QLabel()
        self.body.setObjectName("Body")
        self.body.setWordWrap(True)
        self.body.setTextFormat(Qt.RichText)
        layout.addWidget(self.body)

        layout.addStretch(4)

        self.progress = Progress(len(STEPS))
        layout.addWidget(self.progress)
        layout.addSpacing(22)

        buttons = QHBoxLayout()
        buttons.setSpacing(6)
        self.back = QPushButton("Back")
        self.back.setObjectName("Back")
        self.back.setCursor(Qt.PointingHandCursor)
        self.back.clicked.connect(self.go_back)
        self.next = QPushButton("Next")
        self.next.setObjectName("Next")
        self.next.setCursor(Qt.PointingHandCursor)
        self.next.clicked.connect(self.go_next)
        buttons.addWidget(self.next)
        buttons.addWidget(self.back)
        buttons.addStretch()
        layout.addLayout(buttons)

        QShortcut(QKeySequence(Qt.Key_Right), self, activated=self.go_next)
        QShortcut(QKeySequence(Qt.Key_Left), self, activated=self.go_back)

        self.show_step(0)

    def resizeEvent(self, event):
        self.stage.setGeometry(0, 0, self.width(), self.height())
        self.column.setGeometry(0, 0, PANEL_X, self.height())
        self.stage.lower()
        super().resizeEvent(event)

    def show_step(self, index):
        self.index = index
        step = STEPS[index]
        self.title.setText(step["title"])
        self.body.setText("".join(
            f'<p style="margin:0 0 14px 0; line-height:150%;">{para}</p>'
            for para in step["description"]
        ))
        self.progress.set_index(index)
        self.back.setEnabled(index > 0)
        self.next.setText("Finish" if index == len(STEPS) - 1 else "Next")
        self.stage.show_scene(step["scene"])

    def go_next(self):
        if self.index == len(STEPS) - 1:
            self.close()
            return
        self.show_step(self.index + 1)

    def go_back(self):
        if self.index > 0:
            self.show_step(self.index - 1)

    def closeEvent(self, event):
        subprocess.Popen(
            ["sudo", "bash", "-c", CLEANUP_SCRIPT],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        event.accept()


def main():
    app = QApplication(sys.argv)
    load_fonts()
    window = Welcome()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
