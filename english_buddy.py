"""
English Buddy  -  Advanced English Vocabulary Game  📚
======================================================

Final project for Code in Place (CIP6).

Um jogo grafico (tkinter) para praticar vocabulario de ingles, com 3 NIVEIS de
dificuldade e ilustracoes desenhadas com PROFUNDIDADE (gradientes, sombras,
camadas de luz, reflexos).

NIVEIS:
  - Easy   : objetos concretos. Ve a figura e escolhe a palavra (multipla escolha).
  - Medium : palavras mais avancadas. Figura + DEFINICAO em ingles, multipla escolha.
  - Hard   : TERMOS e ACOES abstratas (navigate, perseverance, illuminate...) com
             ilustracao simbolica. Modo "complete as letras": a palavra aparece com
             lacunas (N A _ I _ A T E) e voce DIGITA a resposta. Botao de dica revela
             uma letra.

Tambem tem Flashcards (modo estudo) com palavra + traducao + definicao + frase.

Roda offline:  python english_buddy.py   (precisa de tkinter, ja incluso no Python)
"""

import math
import random
import tkinter as tk

# ----------------------------------------------------------------------------
# Paleta da interface
# ----------------------------------------------------------------------------
BG = "#eef2f8"
HEADER = "#1f2d52"
HEADER_TEXT = "#ffffff"
BADGE = "#f1c40f"
CARD = "#ffffff"
ACCENT = "#2d6cdf"
GOOD = "#27ae60"
BAD = "#e74c3c"
TEXT = "#22314f"
MUTED = "#8492a6"
LEVEL_COLORS = {1: "#27ae60", 2: "#e67e22", 3: "#c0392b"}

WIN_W = 560
WIN_H = 720
CANVAS_W = 480
CANVAS_H = 300


# ============================================================================
# FERRAMENTAS DE DESENHO COM PROFUNDIDADE
# ============================================================================
def _mix(c1, c2, t):
    """Interpola duas cores hex (#rrggbb) -> simula gradiente (tkinter nao tem)."""
    r = round(int(c1[1:3], 16) + (int(c2[1:3], 16) - int(c1[1:3], 16)) * t)
    g = round(int(c1[3:5], 16) + (int(c2[3:5], 16) - int(c1[3:5], 16)) * t)
    b = round(int(c1[5:7], 16) + (int(c2[5:7], 16) - int(c1[5:7], 16)) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def vgrad(c, x0, y0, x1, y1, top, bot):
    """Gradiente vertical: varias faixas finas indo de 'top' ate 'bot'."""
    steps = max(2, int((y1 - y0) / 2))
    for i in range(steps):
        t = i / (steps - 1)
        ya = y0 + (y1 - y0) * i / steps
        yb = y0 + (y1 - y0) * (i + 1) / steps + 1
        col = _mix(top, bot, t)
        c.create_rectangle(x0, ya, x1, yb, fill=col, outline=col)


def shadow(c, cx, cy, rx, ry, color):
    c.create_oval(cx - rx, cy - ry, cx + rx, cy + ry, fill=color, outline="")


def spark(c, x, y, r, color="#ffffff"):
    c.create_line(x - r, y, x + r, y, fill=color, width=2)
    c.create_line(x, y - r, x, y + r, fill=color, width=2)


# ============================================================================
# ILUSTRACOES  -  NIVEL 1 (objetos concretos)
# ============================================================================
def draw_lighthouse(c):
    vgrad(c, 0, 0, CANVAS_W, 214, "#8fd0ff", "#e6f6ff")
    vgrad(c, 0, 214, CANVAS_W, CANVAS_H, "#3aa0d4", "#16517a")
    for x, y, r in [(95, 52, 24), (124, 54, 30), (152, 56, 22),
                    (360, 44, 26), (392, 47, 32), (420, 50, 22)]:
        c.create_oval(x - r, y - r, x + r, y + r, fill="#ffffff", outline="")
    c.create_oval(168, 222, 312, 268, fill="#4d5860", outline="")
    c.create_oval(178, 216, 302, 250, fill="#6f7d88", outline="")
    yT, yB = 72, 232

    def lx(y):
        return 206 + (224 - 206) * ((yB - y) / (yB - yT))

    def rx(y):
        return 274 + (256 - 274) * ((yB - y) / (yB - yT))

    c.create_polygon(206, yB, 274, yB, 256, yT, 224, yT, fill="#f6f8fb",
                     outline="#c5d0db", width=2)
    c.create_polygon((lx(yB) + rx(yB)) / 2, yB, rx(yB), yB, rx(yT), yT,
                     (lx(yT) + rx(yT)) / 2, yT, fill="#dde6ef", outline="")
    for ya, yb in [(208, 188), (158, 138), (108, 88)]:
        c.create_polygon(lx(ya), ya, rx(ya), ya, rx(yb), yb, lx(yb), yb,
                         fill="#d8423a", outline="")
    c.create_rectangle(218, 64, 262, 74, fill="#2f3e4a", outline="")
    c.create_oval(212, 30, 268, 74, fill="#ffe27a", outline="")
    c.create_polygon(254, 46, 472, 20, 472, 80, fill="#fcf3bf", outline="")
    c.create_rectangle(226, 40, 254, 66, fill="#ffd23f", outline="#2f3e4a", width=2)
    c.create_line(240, 40, 240, 66, fill="#2f3e4a")
    c.create_polygon(220, 40, 240, 16, 260, 40, fill="#c0392b", outline="#922b21", width=2)
    c.create_line(224, yT, 207, yB, fill="#ffffff", width=2)


def draw_hourglass(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#fff3d6", "#e6cca2")
    shadow(c, 240, 262, 92, 14, "#cbad7f")
    for y in (55, 232):
        c.create_rectangle(174, y, 306, y + 18, fill="#8a5a2b", outline="#5e3d1c", width=2)
        c.create_rectangle(174, y + 10, 306, y + 18, fill="#6e431f", outline="")
    c.create_rectangle(182, 73, 192, 232, fill="#7a4d24", outline="#5e3d1c")
    c.create_rectangle(288, 73, 298, 232, fill="#7a4d24", outline="#5e3d1c")
    c.create_polygon(202, 75, 278, 75, 240, 150, fill="#dceef6", outline="#9fc4d6", width=2)
    c.create_polygon(202, 230, 278, 230, 240, 150, fill="#dceef6", outline="#9fc4d6", width=2)
    c.create_polygon(210, 230, 270, 230, 240, 176, fill="#e3ad44", outline="")
    c.create_polygon(214, 230, 266, 230, 240, 186, fill="#f0c873", outline="")
    c.create_polygon(225, 96, 255, 96, 240, 150, fill="#ecc66f", outline="")
    c.create_rectangle(238, 150, 242, 205, fill="#e3ad44", outline="")
    c.create_line(214, 84, 233, 142, fill="#ffffff", width=3)


def draw_compass(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#d2ece8", "#a6cfca")
    shadow(c, 240, 252, 116, 18, "#86b3ae")
    for r, col in [(118, "#8a6508"), (110, "#d4a017"), (102, "#a9791a")]:
        c.create_oval(240 - r, 150 - r, 240 + r, 150 + r, fill=col, outline="")
    c.create_oval(146, 56, 334, 244, fill="#fdf6e3", outline="#b08d57", width=3)
    for i in range(24):
        a = i * math.pi / 12
        r1 = 94 if i % 3 == 0 else 88
        c.create_line(240 + r1 * math.cos(a), 150 + r1 * math.sin(a),
                      240 + 98 * math.cos(a), 150 + 98 * math.sin(a),
                      fill="#7a6a4a", width=2 if i % 3 == 0 else 1)
    for txt, x, y in [("N", 240, 76), ("S", 240, 224), ("E", 316, 150), ("W", 164, 150)]:
        c.create_text(x, y, text=txt, fill="#5e4b2b", font=("Georgia", 15, "bold"))
    c.create_polygon(240, 80, 232, 150, 248, 150, fill="#e74c3c", outline="#a93226")
    c.create_polygon(240, 220, 232, 150, 248, 150, fill="#ecf0f1", outline="#bdc3c7")
    c.create_oval(233, 143, 247, 157, fill="#7f8c8d", outline="#2c3e50", width=2)
    c.create_arc(160, 70, 320, 230, start=42, extent=78, style="arc", outline="#ffffff", width=4)


def draw_umbrella(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#9fb4c4", "#cfdbe4")
    for i in range(26):
        x = 30 + (i * 53) % 440
        y = 40 + (i * 71) % 230
        c.create_line(x, y, x - 5, y + 16, fill="#e2eaf0", width=2)
    xs = [150, 186, 222, 258, 294, 330]
    for i in range(len(xs) - 1):
        col = "#e74c3c" if i % 2 == 0 else "#fbfcfc"
        edge = "#a93226" if i % 2 == 0 else "#cfd6dc"
        midx = (xs[i] + xs[i + 1]) / 2
        c.create_polygon(240, 78, xs[i], 150, midx, 162, xs[i + 1], 150,
                         fill=col, outline=edge, width=2)
    c.create_line(240, 78, 240, 64, fill="#5d6d7e", width=4)
    c.create_oval(236, 58, 244, 66, fill="#34495e", outline="")
    c.create_rectangle(237, 150, 243, 248, fill="#5d6d7e", outline="#34495e")
    c.create_arc(214, 230, 244, 262, start=180, extent=180, style="arc",
                 outline="#5d6d7e", width=6)
    c.create_line(170, 150, 200, 96, fill="#ffffff", width=2)


def draw_telescope(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#16234a", "#3a3f6b")
    for x, y, r in [(70, 60, 2), (120, 40, 3), (170, 80, 2), (300, 50, 2),
                    (340, 90, 3), (110, 120, 2), (400, 140, 2), (60, 150, 2)]:
        spark(c, x, y, r + 2)
    c.create_oval(360, 36, 422, 98, fill="#f7f3d0", outline="")
    c.create_oval(376, 32, 432, 90, fill="#2b3360", outline="")
    for ex in (200, 240, 282):
        c.create_line(240, 198, ex, 278, fill="#6b4f2b", width=6)
    c.create_oval(226, 186, 254, 214, fill="#5d6d7e", outline="#34495e", width=2)
    c.create_line(204, 208, 322, 126, fill="#2c3e50", width=28, capstyle="round")
    c.create_line(204, 208, 322, 126, fill="#5d6d7e", width=18, capstyle="round")
    c.create_line(250, 176, 300, 142, fill="#7f8c9b", width=6, capstyle="round")
    c.create_oval(308, 112, 340, 144, fill="#85c1e9", outline="#2e86c1", width=3)
    c.create_oval(316, 120, 328, 132, fill="#d6eaf8", outline="")
    c.create_line(204, 208, 188, 220, fill="#1c2833", width=10, capstyle="round")
    c.create_line(262, 152, 280, 178, fill="#d4a017", width=5)


def draw_anchor(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#2a8fb0", "#0d3850")
    for x, y, r in [(120, 80, 8), (140, 130, 5), (350, 70, 7), (370, 120, 4),
                    (300, 200, 6), (110, 210, 5)]:
        c.create_oval(x - r, y - r, x + r, y + r, outline="#bfe7f2", width=2)
    c.create_oval(226, 50, 254, 80, outline="#cfd8dc", width=7)
    c.create_line(240, 80, 240, 96, fill="#90a4ae", width=8)
    c.create_line(196, 112, 284, 112, fill="#b0bec5", width=11, capstyle="round")
    c.create_arc(174, 150, 306, 252, start=200, extent=140, style="arc",
                 outline="#90a4ae", width=14)
    c.create_line(240, 96, 240, 214, fill="#b0bec5", width=13, capstyle="round")
    c.create_line(240, 96, 240, 214, fill="#dfe7ea", width=5, capstyle="round")
    c.create_polygon(178, 196, 198, 208, 184, 226, fill="#90a4ae", outline="")
    c.create_polygon(302, 196, 282, 208, 296, 226, fill="#90a4ae", outline="")
    c.create_oval(232, 140, 248, 156, fill="#cfd8dc", outline="#90a4ae", width=2)


def draw_cactus(c):
    vgrad(c, 0, 0, CANVAS_W, 196, "#ffd49a", "#fff0d6")
    c.create_oval(326, 36, 398, 108, fill="#ffb347", outline="")
    c.create_oval(-60, 196, 250, 340, fill="#e7be7c", outline="")
    c.create_oval(210, 206, 540, 360, fill="#d8a968", outline="")
    c.create_rectangle(222, 124, 258, 252, fill="#3e8e41", outline="#2e6b32", width=2)
    c.create_oval(222, 108, 258, 142, fill="#3e8e41", outline="")
    c.create_rectangle(196, 170, 226, 190, fill="#3e8e41", outline="#2e6b32", width=2)
    c.create_rectangle(196, 132, 216, 190, fill="#3e8e41", outline="#2e6b32", width=2)
    c.create_oval(196, 122, 216, 144, fill="#3e8e41", outline="")
    c.create_rectangle(254, 158, 286, 178, fill="#3e8e41", outline="#2e6b32", width=2)
    c.create_rectangle(266, 122, 286, 178, fill="#3e8e41", outline="#2e6b32", width=2)
    c.create_oval(266, 112, 286, 134, fill="#3e8e41", outline="")
    c.create_rectangle(246, 124, 258, 252, fill="#357a39", outline="")
    c.create_line(231, 130, 231, 248, fill="#5cc85f", width=3)
    c.create_oval(226, 96, 254, 118, fill="#ff6f91", outline="#e0559a", width=2)
    for y in range(132, 246, 16):
        c.create_line(222, y, 216, y - 3, fill="#dff0d8", width=1)
        c.create_line(258, y, 264, y - 3, fill="#dff0d8", width=1)


def draw_volcano(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#37245a", "#7a3741")
    for x, y, r in [(150, 60, 3), (330, 50, 2), (400, 90, 3), (90, 110, 2)]:
        spark(c, x, y, r + 1, "#ffd9b3")
    for x, y, r in [(232, 70, 26), (256, 50, 32), (224, 44, 22)]:
        c.create_oval(x - r, y - r, x + r, y + r, fill="#6b5566", outline="")
    c.create_polygon(118, 252, 240, 92, 362, 252, fill="#4a3b34", outline="#2e2622", width=2)
    c.create_polygon(240, 92, 362, 252, 240, 252, fill="#392d28", outline="")
    c.create_oval(206, 86, 274, 116, fill="#ff5722", outline="")
    c.create_oval(216, 90, 264, 112, fill="#ffc107", outline="")
    c.create_polygon(230, 102, 250, 102, 268, 252, 224, 252, fill="#ff7043", outline="")
    c.create_line(240, 108, 236, 160, 246, 200, 240, 250, fill="#ffd54f", width=3)
    for x, y, r in [(228, 70, 3), (252, 64, 2), (240, 56, 3), (262, 78, 2)]:
        c.create_oval(x - r, y - r, x + r, y + r, fill="#ff8a3d", outline="")


def draw_windmill(c):
    vgrad(c, 0, 0, CANVAS_W, 210, "#a9d8ff", "#e6f5ff")
    vgrad(c, 0, 210, CANVAS_W, CANVAS_H, "#7cb342", "#4f7d2a")
    c.create_oval(70, 40, 128, 98, fill="#ffe27a", outline="")
    c.create_polygon(196, 226, 284, 226, 266, 110, 214, 110, fill="#ecdcb4",
                     outline="#bfa46f", width=2)
    c.create_polygon(240, 226, 284, 226, 266, 110, 240, 110, fill="#dccb9d", outline="")
    c.create_arc(210, 84, 270, 136, start=0, extent=180, fill="#7a4d24",
                 outline="#5e3d1c", width=2)
    cx, cy = 240, 112
    for ang in (35, 125, 215, 305):
        a = math.radians(ang)
        ex, ey = cx + 76 * math.cos(a), cy + 76 * math.sin(a)
        c.create_line(cx, cy, ex, ey, fill="#5e3d1c", width=4)
        ox, oy = 10 * math.cos(a + math.pi / 2), 10 * math.sin(a + math.pi / 2)
        c.create_polygon(cx, cy, ex, ey, ex + ox, ey + oy, cx + ox, cy + oy,
                         fill="#f5deb3", outline="#caa85f")
    c.create_oval(232, 104, 248, 120, fill="#5e3d1c", outline="#3e2a13")
    c.create_rectangle(228, 188, 252, 226, fill="#7a4d24", outline="#5e3d1c")
    c.create_rectangle(222, 150, 236, 166, fill="#9fd3ff", outline="#5a86b0")
    c.create_rectangle(244, 150, 258, 166, fill="#9fd3ff", outline="#5a86b0")


def draw_sailboat(c):
    vgrad(c, 0, 0, CANVAS_W, 214, "#bfe9ff", "#eef9ff")
    vgrad(c, 0, 214, CANVAS_W, CANVAS_H, "#5dade2", "#1b557a")
    c.create_oval(58, 38, 112, 92, fill="#ffe27a", outline="")
    c.create_line(240, 66, 240, 210, fill="#7a5230", width=4)
    c.create_polygon(240, 70, 240, 202, 332, 202, fill="#fdfefe", outline="#d5dbdb", width=2)
    c.create_polygon(240, 124, 240, 202, 292, 202, fill="#e8edee", outline="")
    c.create_polygon(240, 80, 240, 196, 172, 196, fill="#f3f6f6", outline="#d5dbdb", width=2)
    c.create_polygon(158, 206, 322, 206, 300, 242, 180, 242, fill="#b03a2e",
                     outline="#7e271d", width=2)
    c.create_polygon(158, 206, 322, 206, 312, 222, 168, 222, fill="#e74c3c", outline="")
    c.create_polygon(180, 246, 300, 246, 290, 260, 190, 260, fill="#1c5d8c", outline="")
    for x in range(20, 480, 60):
        c.create_arc(x, 224, x + 40, 244, start=0, extent=180, style="arc",
                     outline="#bfe3f5", width=2)


# ============================================================================
# ILUSTRACOES  -  NIVEL 2 (palavras avancadas)
# ============================================================================
def draw_summit(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#bfe3ff", "#eaf6ff")
    c.create_oval(384, 40, 444, 100, fill="#fff2b0", outline="")
    c.create_polygon(0, 256, 120, 150, 250, 256, fill="#a8bccd", outline="")
    c.create_polygon(220, 256, 350, 160, 480, 256, fill="#bccddb", outline="")
    c.create_polygon(90, 264, 240, 70, 392, 264, fill="#6b7e91", outline="#4a5a6b", width=2)
    c.create_polygon(240, 70, 392, 264, 240, 264, fill="#586a7c", outline="")
    c.create_polygon(240, 70, 296, 138, 270, 150, 250, 128, 226, 150, 204, 138,
                     fill="#ffffff", outline="")
    c.create_line(240, 72, 240, 40, fill="#7a4d24", width=3)
    c.create_polygon(240, 40, 274, 49, 240, 58, fill="#e74c3c", outline="")


def draw_harvest(c):
    vgrad(c, 0, 0, CANVAS_W, 184, "#ffd98f", "#fff3d2")
    c.create_oval(58, 44, 126, 112, fill="#ffb347", outline="")
    vgrad(c, 0, 184, CANVAS_W, CANVAS_H, "#e6bd55", "#c79e3c")
    for i in range(11):
        x = 50 + i * 38
        c.create_line(x, 300, x, 168, fill="#a9781a", width=3)
        for dx, dy in [(0, -2), (-7, 10), (7, 10), (-5, 22), (5, 22)]:
            c.create_oval(x + dx - 6, 150 + dy, x + dx + 6, 162 + dy,
                          fill="#e3b341", outline="#a87f1f")


def draw_lantern(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#10203a", "#27405e")
    c.create_oval(150, 60, 330, 250, fill="#22324d", outline="")
    c.create_oval(180, 80, 300, 230, fill="#2b3d59", outline="")
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        c.create_line(240 + 36 * math.cos(a), 150 + 36 * math.sin(a),
                      240 + 120 * math.cos(a), 150 + 120 * math.sin(a),
                      fill="#3c4a30", width=2)
    c.create_arc(218, 52, 262, 84, start=0, extent=180, style="arc", outline="#9aa7b3", width=4)
    c.create_rectangle(228, 70, 252, 84, fill="#7f8c99", outline="#5b6670")
    c.create_polygon(224, 86, 256, 86, 266, 200, 214, 200, fill="#5b6670",
                     outline="#3d454d", width=2)
    c.create_rectangle(228, 92, 252, 192, fill="#fff4c0", outline="#d4a017", width=2)
    c.create_polygon(240, 150, 232, 174, 248, 174, fill="#ff8a3d", outline="")
    c.create_polygon(240, 158, 234, 174, 246, 174, fill="#ffd54f", outline="")
    c.create_rectangle(210, 200, 270, 214, fill="#5b6670", outline="#3d454d")


def draw_bridge(c):
    vgrad(c, 0, 0, CANVAS_W, 200, "#cfe8ff", "#eef7ff")
    vgrad(c, 0, 200, CANVAS_W, CANVAS_H, "#5dade2", "#21618c")
    c.create_arc(118, 138, 362, 380, start=0, extent=180, style="arc",
                 outline="#c9b79a", width=26)
    c.create_rectangle(96, 132, 384, 150, fill="#d8c7a6", outline="#9c8a6f", width=2)
    for x in range(110, 380, 30):
        c.create_line(x, 132, x, 120, fill="#9c8a6f", width=3)
    c.create_line(96, 120, 384, 120, fill="#b6a482", width=4)
    c.create_arc(140, 224, 340, 360, start=0, extent=180, style="arc",
                 outline="#3f86b8", width=8)


def draw_comet(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#0f1a3a", "#2a2f57")
    for x, y, r in [(60, 70, 2), (120, 200, 2), (180, 120, 2), (250, 60, 2),
                    (150, 250, 2), (90, 150, 2), (300, 220, 2)]:
        spark(c, x, y, r + 1)
    c.create_polygon(360, 78, 430, 44, 300, 156, fill="#aecbff", outline="")
    c.create_polygon(360, 86, 416, 58, 322, 152, fill="#e8f0ff", outline="")
    c.create_oval(346, 70, 392, 116, fill="#ffffff", outline="")
    c.create_oval(354, 78, 384, 108, fill="#cfe2ff", outline="")
    spark(c, 369, 93, 14, "#ffffff")


def draw_blossom(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#fde6ef", "#fff6fa")
    c.create_line(36, 268, 312, 116, fill="#6e4b2a", width=9, capstyle="round")
    c.create_line(176, 200, 268, 150, fill="#6e4b2a", width=5, capstyle="round")
    c.create_line(118, 234, 150, 178, fill="#6e4b2a", width=5, capstyle="round")

    def flower(cx, cy, s):
        for k in range(5):
            a = k * 2 * math.pi / 5 - math.pi / 2
            px, py = cx + s * math.cos(a), cy + s * math.sin(a)
            c.create_oval(px - s, py - s, px + s, py + s, fill="#ff9ec4", outline="#f06ea3")
        c.create_oval(cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55,
                      fill="#ffe08a", outline="")

    for cx, cy, s in [(312, 116, 15), (268, 150, 13), (150, 178, 13),
                      (118, 234, 12), (212, 166, 11)]:
        flower(cx, cy, s)
    for bx, by in [(338, 104), (290, 132), (96, 250)]:
        c.create_oval(bx - 6, by - 6, bx + 6, by + 6, fill="#ff7eb0", outline="#e0559a")


# ============================================================================
# ILUSTRACOES  -  NIVEL 3 (termos / acoes abstratas, simbolico)
# ============================================================================
def draw_navigate(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#ecdcb4", "#d8c69a")
    for y in range(40, 300, 40):
        c.create_line(20, y, 460, y, fill="#dcca9f", width=1)
    pts = [(80, 240), (170, 188), (260, 214), (340, 140), (410, 92)]
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        for s in range(9):
            t = s / 9
            c.create_oval(x0 + (x1 - x0) * t - 2, y0 + (y1 - y0) * t - 2,
                          x0 + (x1 - x0) * t + 2, y0 + (y1 - y0) * t + 2,
                          fill="#8a5a2b", outline="")
    c.create_oval(72, 232, 88, 248, fill="#2e6b32", outline="")
    c.create_line(402, 84, 418, 100, fill="#c0392b", width=4)
    c.create_line(418, 84, 402, 100, fill="#c0392b", width=4)
    cx, cy = 124, 96
    c.create_oval(cx - 46, cy - 46, cx + 46, cy + 46, fill="#f7eccb", outline="#b08d57", width=2)
    c.create_polygon(cx, cy - 42, cx + 11, cy, cx, cy + 42, cx - 11, cy, fill="#2d6cdf",
                     outline="#1f4ea3")
    c.create_polygon(cx - 42, cy, cx, cy - 11, cx + 42, cy, cx, cy + 11, fill="#aac4ef",
                     outline="#1f4ea3")
    c.create_text(cx, cy - 54, text="N", font=("Georgia", 11, "bold"), fill="#34495e")


def draw_illuminate(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#1a1a2e", "#2c2c44")
    for r, col in [(122, "#2b2b1c"), (98, "#46401f"), (74, "#6e6320")]:
        c.create_oval(240 - r, 138 - r, 240 + r, 138 + r, fill=col, outline="")
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        c.create_line(240 + 72 * math.cos(a), 138 + 72 * math.sin(a),
                      240 + 108 * math.cos(a), 138 + 108 * math.sin(a),
                      fill="#ffe066", width=3, capstyle="round")
    c.create_oval(206, 84, 274, 152, fill="#fff4b0", outline="#f1c40f", width=2)
    c.create_oval(216, 92, 250, 120, fill="#fffbe0", outline="")
    c.create_line(228, 120, 234, 134, 240, 118, 246, 134, 252, 120, fill="#e67e22", width=2)
    c.create_rectangle(224, 152, 256, 170, fill="#9aa0a6", outline="#6e747a")
    c.create_rectangle(228, 170, 252, 186, fill="#7f868c", outline="#5b6065")
    for yy in (156, 162):
        c.create_line(224, yy, 256, yy, fill="#6e747a")


def draw_perseverance(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#f0a868", "#ffd9a0")
    c.create_oval(338, 46, 404, 112, fill="#ffd060", outline="")
    c.create_polygon(0, 300, 360, 60, 480, 84, 480, 300, fill="#6b5b73", outline="#4a3d52")
    c.create_polygon(0, 300, 360, 60, 200, 300, fill="#5a4b63", outline="")
    c.create_line(0, 300, 360, 60, fill="#8a7a93", width=3)
    c.create_line(360, 60, 360, 26, fill="#ffffff", width=3)
    c.create_polygon(360, 26, 394, 35, 360, 44, fill="#e74c3c", outline="")
    px, py = 180, 180
    c.create_line(px + 6, py - 34, px + 42, py - 52, fill="#8a5a2b", width=2)
    c.create_line(px, py, px - 9, py - 22, fill="#2c3e50", width=4)
    c.create_oval(px - 17, py - 36, px - 3, py - 22, fill="#f0c27b", outline="#2c3e50", width=2)
    c.create_line(px - 9, py - 28, px + 8, py - 36, fill="#2c3e50", width=3)
    c.create_line(px, py, px - 7, py + 8, fill="#2c3e50", width=4)
    c.create_line(px, py, px + 9, py + 5, fill="#2c3e50", width=4)


def draw_reflection(c):
    vgrad(c, 0, 0, CANVAS_W, 150, "#ffd6a8", "#ffeccb")
    c.create_oval(330, 38, 386, 94, fill="#ff9e5e", outline="")
    c.create_polygon(40, 150, 158, 62, 276, 150, fill="#7a6a8c", outline="")
    c.create_polygon(196, 150, 320, 42, 444, 150, fill="#6b5b7d", outline="")
    c.create_polygon(320, 42, 358, 74, 342, 84, 328, 70, 314, 84, fill="#ffffff", outline="")
    vgrad(c, 0, 150, CANVAS_W, CANVAS_H, "#9fb6c9", "#5d6e8a")
    c.create_polygon(40, 150, 158, 238, 276, 150, fill="#5a4f68", outline="")
    c.create_polygon(196, 150, 320, 258, 444, 150, fill="#4f4460", outline="")
    c.create_oval(330, 206, 386, 250, fill="#dd7e4d", outline="")
    for y in range(168, 292, 16):
        c.create_line(50, y, 430, y, fill="#aebfd0", width=1)


def draw_solitude(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#1d2b50", "#3a4a73")
    c.create_oval(356, 38, 414, 96, fill="#f3f0d0", outline="")
    c.create_oval(372, 34, 426, 88, fill="#28365c", outline="")
    for x, y, r in [(80, 70, 2), (140, 50, 3), (210, 90, 2), (300, 60, 2), (110, 140, 2)]:
        spark(c, x, y, r + 1, "#cfd8ef")
    c.create_oval(-120, 250, 600, 470, fill="#2a3a5e", outline="")
    c.create_line(160, 272, 160, 150, fill="#101a30", width=7, capstyle="round")
    for x0, y0, x1, y1 in [(160, 182, 128, 150), (160, 182, 192, 150),
                           (160, 166, 138, 138), (160, 166, 184, 138),
                           (160, 150, 160, 126)]:
        c.create_line(x0, y0, x1, y1, fill="#101a30", width=4, capstyle="round")


def draw_tempest(c):
    vgrad(c, 0, 0, CANVAS_W, CANVAS_H, "#3a4250", "#5b6470")
    for x, y, r in [(140, 92, 46), (200, 76, 56), (272, 92, 50), (322, 100, 38), (108, 110, 34)]:
        c.create_oval(x - r, y - r, x + r, y + r, fill="#2c333d", outline="")
    for x, y, r in [(162, 84, 38), (216, 72, 46), (266, 86, 40)]:
        c.create_oval(x - r, y - r, x + r, y + r, fill="#3b434f", outline="")
    c.create_polygon(232, 120, 210, 182, 236, 178, 214, 252, 262, 168, 236, 172, 254, 120,
                     fill="#ffd54f", outline="#f1c40f")
    for i in range(42):
        x = 20 + (i * 53) % 450
        y = 140 + (i * 37) % 150
        c.create_line(x, y, x - 6, y + 14, fill="#9fb0c0", width=2)


# ============================================================================
# VOCABULARIO  (level 1/2/3) + traducao, definicao e frase de exemplo
# ============================================================================
WORDS = [
    # ---- Level 1: objetos concretos ----
    {"lvl": 1, "en": "Lighthouse", "pt": "Farol", "draw": draw_lighthouse,
     "ex": "The lighthouse guided the ships safely back to shore."},
    {"lvl": 1, "en": "Hourglass", "pt": "Ampulheta", "draw": draw_hourglass,
     "ex": "Time slipped away like sand through an hourglass."},
    {"lvl": 1, "en": "Compass", "pt": "Bussola", "draw": draw_compass,
     "ex": "A reliable compass always points to the north."},
    {"lvl": 1, "en": "Umbrella", "pt": "Guarda-chuva", "draw": draw_umbrella,
     "ex": "She opened her umbrella as the downpour began."},
    {"lvl": 1, "en": "Telescope", "pt": "Telescopio", "draw": draw_telescope,
     "ex": "He gazed at distant galaxies through the telescope."},
    {"lvl": 1, "en": "Anchor", "pt": "Ancora", "draw": draw_anchor,
     "ex": "The crew dropped the anchor in the sheltered bay."},
    {"lvl": 1, "en": "Cactus", "pt": "Cacto", "draw": draw_cactus,
     "ex": "A cactus can thrive with remarkably little water."},
    {"lvl": 1, "en": "Volcano", "pt": "Vulcao", "draw": draw_volcano,
     "ex": "The dormant volcano erupted without any warning."},
    {"lvl": 1, "en": "Windmill", "pt": "Moinho", "draw": draw_windmill,
     "ex": "The old windmill creaked as it turned in the breeze."},
    {"lvl": 1, "en": "Sailboat", "pt": "Veleiro", "draw": draw_sailboat,
     "ex": "The sailboat glided gracefully across the harbour."},

    # ---- Level 2: palavras avancadas ----
    {"lvl": 2, "en": "Summit", "pt": "Cume", "draw": draw_summit,
     "def": "The highest point of a mountain.",
     "ex": "After hours of climbing, they reached the summit at dawn."},
    {"lvl": 2, "en": "Harvest", "pt": "Colheita", "draw": draw_harvest,
     "def": "The gathering of ripe crops from the fields.",
     "ex": "The farmers celebrated a bountiful harvest this autumn."},
    {"lvl": 2, "en": "Lantern", "pt": "Lampiao", "draw": draw_lantern,
     "def": "A portable case that protects a flame or light.",
     "ex": "A single lantern lit the path through the forest."},
    {"lvl": 2, "en": "Bridge", "pt": "Ponte", "draw": draw_bridge,
     "def": "A structure built to cross over a river or gap.",
     "ex": "An ancient stone bridge spanned the rushing river."},
    {"lvl": 2, "en": "Comet", "pt": "Cometa", "draw": draw_comet,
     "def": "An icy body that streaks the sky with a glowing tail.",
     "ex": "A bright comet blazed across the midnight sky."},
    {"lvl": 2, "en": "Blossom", "pt": "Flor (de arvore)", "draw": draw_blossom,
     "def": "The flower of a tree, especially in spring.",
     "ex": "Cherry blossom covered the park in soft pink."},

    # ---- Level 3: termos / acoes abstratas ----
    {"lvl": 3, "en": "Navigate", "pt": "Navegar", "draw": draw_navigate,
     "def": "To plan and steer a course across land, sea, or air.",
     "ex": "Sailors learned to navigate by the stars."},
    {"lvl": 3, "en": "Illuminate", "pt": "Iluminar", "draw": draw_illuminate,
     "def": "To light something up or make it clear.",
     "ex": "Lanterns illuminate the narrow alley at night."},
    {"lvl": 3, "en": "Perseverance", "pt": "Perseveranca", "draw": draw_perseverance,
     "def": "Steady persistence in spite of difficulty.",
     "ex": "Her perseverance finally turned failure into success."},
    {"lvl": 3, "en": "Reflection", "pt": "Reflexo", "draw": draw_reflection,
     "def": "An image thrown back by a mirror or water.",
     "ex": "The mountains cast a perfect reflection on the lake."},
    {"lvl": 3, "en": "Solitude", "pt": "Solidao", "draw": draw_solitude,
     "def": "The state of being alone, often peacefully.",
     "ex": "He found peace in the solitude of the old library."},
    {"lvl": 3, "en": "Tempest", "pt": "Tempestade", "draw": draw_tempest,
     "def": "A violent storm with strong winds.",
     "ex": "The tempest tore the sails and rocked the ship."},
]

LEVEL_NAME = {1: "Easy", 2: "Medium", 3: "Hard"}


def pool(level):
    return [w for w in WORDS if w["lvl"] == level]


# ============================================================================
# APP
# ============================================================================
class EnglishBuddy:
    def __init__(self, root):
        self.root = root
        root.title("English Buddy  -  Advanced English Game")
        root.geometry(f"{WIN_W}x{WIN_H}")
        root.resizable(False, False)
        root.configure(bg=BG)

        header = tk.Frame(root, bg=HEADER, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="English Buddy", bg=HEADER, fg=HEADER_TEXT,
                 font=("Segoe UI", 22, "bold")).pack(side="left", padx=(20, 10))
        tk.Label(header, text=" ADVANCED ", bg=BADGE, fg="#3a2e00",
                 font=("Segoe UI", 9, "bold")).pack(side="left", pady=24)
        tk.Label(header, text="vocabulary game", bg=HEADER, fg="#aeb9d6",
                 font=("Segoe UI", 11)).pack(side="left", padx=10)

        self.content = tk.Frame(root, bg=BG)
        self.content.pack(fill="both", expand=True)
        self.show_menu()

    # --- utilidades ---------------------------------------------------------
    def clear(self):
        for w in self.content.winfo_children():
            w.destroy()

    def make_button(self, parent, text, command, bg=ACCENT, fg="#ffffff", w=18, **kw):
        return tk.Button(parent, text=text, command=command, bg=bg, fg=fg,
                         activebackground=bg, activeforeground=fg,
                         font=("Segoe UI", 13, "bold"), relief="flat",
                         width=w, pady=10, cursor="hand2", bd=0, **kw)

    def new_canvas(self, parent):
        return tk.Canvas(parent, width=CANVAS_W, height=CANVAS_H, bg=CARD,
                         highlightthickness=2, highlightbackground="#d4dce8")

    # --- MENU ---------------------------------------------------------------
    def show_menu(self):
        self.clear()
        tk.Label(self.content, text="📚", bg=BG, font=("Segoe UI", 56)).pack(pady=(46, 0))
        tk.Label(self.content, text="Train your English", bg=BG, fg=TEXT,
                 font=("Segoe UI", 24, "bold")).pack(pady=(8, 4))
        tk.Label(self.content, text="3 niveis  •  ilustracoes com profundidade",
                 bg=BG, fg=MUTED, font=("Segoe UI", 12)).pack(pady=(0, 34))
        self.make_button(self.content, "📖  Flashcards (study)",
                         self.show_flashcards, w=24).pack(pady=8)
        self.make_button(self.content, "❓  Quiz (test yourself)",
                         self.show_levels, bg=GOOD, w=24).pack(pady=8)
        tk.Label(self.content, text=f"{len(WORDS)} words  •  Code in Place",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(side="bottom", pady=16)

    # --- ESCOLHA DE NIVEL ---------------------------------------------------
    def show_levels(self):
        self.clear()
        tk.Label(self.content, text="Choose a level", bg=BG, fg=TEXT,
                 font=("Segoe UI", 22, "bold")).pack(pady=(46, 6))
        tk.Label(self.content, text="A dificuldade aumenta a cada nivel",
                 bg=BG, fg=MUTED, font=("Segoe UI", 12)).pack(pady=(0, 26))
        infos = [
            (1, "🟢  Easy", "Figuras • multipla escolha"),
            (2, "🟠  Medium", "Palavras avancadas • com definicao"),
            (3, "🔴  Hard", "Termos abstratos • complete as letras"),
        ]
        for lvl, label, sub in infos:
            card = tk.Frame(self.content, bg=CARD, highlightthickness=1,
                            highlightbackground="#d4dce8")
            card.pack(pady=7, ipadx=10, ipady=6)
            tk.Button(card, text=label, command=lambda l=lvl: self.start_quiz(l),
                      bg=CARD, fg=LEVEL_COLORS[lvl], activebackground=CARD,
                      font=("Segoe UI", 15, "bold"), relief="flat", width=16,
                      cursor="hand2", bd=0).pack()
            tk.Label(card, text=sub, bg=CARD, fg=MUTED,
                     font=("Segoe UI", 10)).pack(pady=(0, 4))
        self.make_button(self.content, "⌂  Back to menu", self.show_menu,
                         bg="#bdc3c7", fg=TEXT, w=18).pack(pady=22)

    # --- FLASHCARDS ---------------------------------------------------------
    def show_flashcards(self, index=0, show_pt=True):
        self.clear()
        word = WORDS[index]

        bar = tk.Frame(self.content, bg=BG)
        bar.pack(side="bottom", fill="x", pady=(2, 12))
        tk.Label(bar, text=f"Card {index + 1} of {len(WORDS)}", bg=BG, fg=MUTED,
                 font=("Segoe UI", 10)).pack(pady=(0, 6))
        nav = tk.Frame(bar, bg=BG)
        nav.pack()
        prev_i, next_i = (index - 1) % len(WORDS), (index + 1) % len(WORDS)
        self.make_button(nav, "◀ Prev", lambda: self.show_flashcards(prev_i, show_pt),
                         bg="#95a5a6", w=9).grid(row=0, column=0, padx=5)
        self.make_button(nav, "Hide" if show_pt else "Show",
                         lambda: self.show_flashcards(index, not show_pt),
                         bg="#8e7cc3", w=9).grid(row=0, column=1, padx=5)
        self.make_button(nav, "Next ▶", lambda: self.show_flashcards(next_i, show_pt),
                         w=9).grid(row=0, column=2, padx=5)
        self.make_button(nav, "⌂ Menu", self.show_menu, bg="#bdc3c7", fg=TEXT,
                         w=9).grid(row=0, column=3, padx=5)

        canvas = self.new_canvas(self.content)
        canvas.pack(pady=(14, 6))
        word["draw"](canvas)
        head = tk.Frame(self.content, bg=BG)
        head.pack()
        tk.Label(head, text=word["en"], bg=BG, fg=ACCENT,
                 font=("Segoe UI", 26, "bold")).pack(side="left")
        tk.Label(head, text=f"  {LEVEL_NAME[word['lvl']]}", bg=BG,
                 fg=LEVEL_COLORS[word["lvl"]], font=("Segoe UI", 11, "bold")).pack(side="left")
        tk.Label(self.content, text=word["pt"] if show_pt else "• • •", bg=BG, fg=MUTED,
                 font=("Segoe UI", 14, "italic")).pack()
        if word.get("def"):
            tk.Label(self.content, text=word["def"], bg=BG, fg=TEXT,
                     font=("Segoe UI", 11, "bold"), wraplength=460,
                     justify="center").pack(pady=(6, 0))
        tk.Label(self.content, text=f"“{word['ex']}”", bg=BG, fg=MUTED,
                 font=("Segoe UI", 10, "italic"), wraplength=460,
                 justify="center").pack(pady=(4, 0))

    # --- QUIZ (comum) -------------------------------------------------------
    def start_quiz(self, level):
        self.level = level
        self.qpool = pool(level)
        self.quiz_order = random.sample(range(len(self.qpool)), len(self.qpool))
        self.quiz_pos = 0
        self.quiz_score = 0
        self.show_question()

    def _quiz_header(self):
        top = tk.Frame(self.content, bg=BG)
        top.pack(fill="x", padx=20, pady=(12, 0))
        tk.Label(top, text=f"{LEVEL_NAME[self.level]}  •  "
                           f"Question {self.quiz_pos + 1}/{len(self.quiz_order)}",
                 bg=BG, fg=LEVEL_COLORS[self.level],
                 font=("Segoe UI", 12, "bold")).pack(side="left")
        tk.Label(top, text=f"Score: {self.quiz_score}", bg=BG, fg=GOOD,
                 font=("Segoe UI", 12, "bold")).pack(side="right")

    def _bottom_bar(self):
        bottom = tk.Frame(self.content, bg=BG)
        bottom.pack(side="bottom", fill="x", pady=(4, 14))
        self.feedback = tk.Label(bottom, text="", bg=BG, font=("Segoe UI", 13, "bold"))
        self.feedback.pack(pady=(0, 6))
        self.next_holder = tk.Frame(bottom, bg=BG)
        self.next_holder.pack()

    def show_question(self):
        self.clear()
        if self.quiz_pos >= len(self.quiz_order):
            self.show_results()
            return
        word = self.qpool[self.quiz_order[self.quiz_pos]]
        self.current_word = word
        if self.level == 3:
            self.show_completion(word)
        else:
            self.show_multiple_choice(word)

    # --- QUIZ: multipla escolha (Easy / Medium) -----------------------------
    def show_multiple_choice(self, word):
        self._quiz_header()
        self._bottom_bar()
        canvas = self.new_canvas(self.content)
        canvas.pack(pady=(10, 6))
        word["draw"](canvas)
        if self.level == 2 and word.get("def"):
            tk.Label(self.content, text=word["def"], bg=BG, fg=TEXT,
                     font=("Segoe UI", 11, "italic"), wraplength=460,
                     justify="center").pack(pady=(0, 2))
        tk.Label(self.content, text="Which word is it?", bg=BG, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(pady=(2, 6))
        wrong = random.sample([w for w in self.qpool if w["en"] != word["en"]], 3)
        options = wrong + [word]
        random.shuffle(options)
        self.option_buttons = []
        grid = tk.Frame(self.content, bg=BG)
        grid.pack(pady=2)
        for i, opt in enumerate(options):
            b = self.make_button(grid, opt["en"], lambda o=opt: self.answer_mc(o), w=14)
            b.grid(row=i // 2, column=i % 2, padx=8, pady=7)
            self.option_buttons.append((b, opt))

    def answer_mc(self, chosen):
        correct = self.current_word
        for b, opt in self.option_buttons:
            b.config(state="disabled")
            if opt["en"] == correct["en"]:
                b.config(bg=GOOD, fg="#ffffff", disabledforeground="#ffffff")
            elif opt["en"] == chosen["en"]:
                b.config(bg=BAD, fg="#ffffff", disabledforeground="#ffffff")
        if chosen["en"] == correct["en"]:
            self.quiz_score += 1
            self.feedback.config(text="✔ Correct!  Well done!", fg=GOOD)
        else:
            self.feedback.config(text=f"✗ It was \"{correct['en']}\"  ({correct['pt']})", fg=BAD)
        self._advance_button()

    # --- QUIZ: completar as letras (Hard) -----------------------------------
    def show_completion(self, word):
        self._quiz_header()
        self._bottom_bar()
        canvas = self.new_canvas(self.content)
        canvas.pack(pady=(10, 4))
        word["draw"](canvas)

        self.target = word["en"]
        n = len(self.target)
        hidden = list(range(1, n))
        random.shuffle(hidden)
        n_show = max(1, round(n * 0.3)) - 1            # alem da 1a letra
        self.revealed = {0} | set(hidden[:n_show])
        self.solved = False

        tk.Label(self.content, text=word["def"], bg=BG, fg=TEXT,
                 font=("Segoe UI", 11, "italic"), wraplength=460,
                 justify="center").pack(pady=(2, 4))
        self.pattern_lbl = tk.Label(self.content, text=self._pattern(), bg=BG, fg=ACCENT,
                                    font=("Consolas", 22, "bold"))
        self.pattern_lbl.pack(pady=(2, 4))
        self.entry = tk.Entry(self.content, font=("Segoe UI", 16), justify="center", width=20)
        self.entry.pack(pady=(0, 6))
        self.entry.focus_set()
        self.entry.bind("<Return>", lambda e: self.check_completion())

        row = tk.Frame(self.content, bg=BG)
        row.pack()
        self.make_button(row, "✓ Check", self.check_completion, bg=GOOD,
                         w=10).grid(row=0, column=0, padx=5)
        self.hint_btn = self.make_button(row, "💡 Hint", self.give_hint, bg="#8e7cc3", w=10)
        self.hint_btn.grid(row=0, column=1, padx=5)
        self.make_button(row, "↪ Skip", self.skip_completion, bg="#95a5a6",
                         w=10).grid(row=0, column=2, padx=5)

    def _pattern(self):
        return "  ".join(ch if i in self.revealed else "_"
                         for i, ch in enumerate(self.target))

    def give_hint(self):
        if self.solved:
            return
        hidden = [i for i in range(len(self.target)) if i not in self.revealed]
        if not hidden:
            return
        self.revealed.add(random.choice(hidden))
        self.pattern_lbl.config(text=self._pattern())
        if len([i for i in range(len(self.target)) if i not in self.revealed]) == 0:
            self.hint_btn.config(state="disabled")

    def check_completion(self):
        if self.solved:
            return
        ans = self.entry.get().strip().lower()
        if ans == self.target.lower():
            self.solved = True
            self.quiz_score += 1
            self.revealed = set(range(len(self.target)))
            self.pattern_lbl.config(text=self._pattern(), fg=GOOD)
            self.entry.config(state="disabled")
            self.hint_btn.config(state="disabled")
            self.feedback.config(text="✔ Correct!  Well done!", fg=GOOD)
            self._advance_button()
        else:
            self.feedback.config(text="✗ Not quite - try again (or use a hint)", fg=BAD)

    def skip_completion(self):
        if self.solved:
            return
        self.solved = True
        self.revealed = set(range(len(self.target)))
        self.pattern_lbl.config(text=self._pattern(), fg=BAD)
        self.entry.config(state="disabled")
        self.hint_btn.config(state="disabled")
        self.feedback.config(text=f"The word was \"{self.target}\"  ({self.current_word['pt']})",
                             fg=BAD)
        self._advance_button()

    # --- avanco -------------------------------------------------------------
    def _advance_button(self):
        self.quiz_pos += 1
        nxt = "See result ▶" if self.quiz_pos >= len(self.quiz_order) else "Next ▶"
        self.make_button(self.next_holder, nxt, self.show_question, w=16).pack()

    # --- RESULTADO ----------------------------------------------------------
    def show_results(self):
        self.clear()
        total, score = len(self.quiz_order), self.quiz_score
        pct = round(100 * score / total)
        if pct == 100:
            emoji, msg = "🏆", "Flawless! Your English is sharp."
        elif pct >= 70:
            emoji, msg = "🎉", "Great job! Keep it up."
        elif pct >= 40:
            emoji, msg = "💪", "Good start - keep practising."
        else:
            emoji, msg = "📚", "No worries - practice makes perfect."
        tk.Label(self.content, text=emoji, bg=BG, font=("Segoe UI", 64)).pack(pady=(46, 6))
        tk.Label(self.content, text=f"{score} / {total} correct", bg=BG, fg=TEXT,
                 font=("Segoe UI", 28, "bold")).pack()
        tk.Label(self.content, text=f"{LEVEL_NAME[self.level]}  •  {pct}% accuracy",
                 bg=BG, fg=ACCENT, font=("Segoe UI", 16, "bold")).pack(pady=(2, 10))
        tk.Label(self.content, text=msg, bg=BG, fg=MUTED,
                 font=("Segoe UI", 13)).pack(pady=(0, 26))
        self.make_button(self.content, "🔁  Play again",
                         lambda: self.start_quiz(self.level), w=20).pack(pady=6)
        self.make_button(self.content, "🎚  Choose level", self.show_levels,
                         bg="#8e7cc3", w=20).pack(pady=6)
        self.make_button(self.content, "⌂  Back to menu", self.show_menu,
                         bg="#bdc3c7", fg=TEXT, w=20).pack(pady=6)


def main():
    root = tk.Tk()
    EnglishBuddy(root)
    root.mainloop()


if __name__ == "__main__":
    main()
