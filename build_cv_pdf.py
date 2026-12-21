"""Genera el CV en PDF (estilo infografía) de Leidy Diana Principe Quispe.

Uso:  python build_cv_pdf.py
Requiere: reportlab (pip install reportlab)

Las fuentes Inter (licencia OFL) están en assets/fonts y los logos en
assets/tech/png, así que el resultado es el mismo en cualquier sistema.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output" / "pdf" / "CV_Leidy_Diana_Principe_Quispe.pdf"
PHOTO = ROOT / "img1.jpeg"
FONTS = ROOT / "assets" / "fonts"
LOGOS = ROOT / "assets" / "tech" / "png"
W, H = A4
M = 34  # margen lateral

# Paleta (misma identidad que el portafolio web)
INK = colors.HexColor("#1E1B4B")
INK_2 = colors.HexColor("#34355A")
MUTED = colors.HexColor("#5E6078")
LINE = colors.HexColor("#E0DFEC")
ACCENT = colors.HexColor("#D33F57")
ACCENT_LIGHT = colors.HexColor("#FF8FA0")
ACCENT_SOFT = colors.HexColor("#FDE7EA")
TECH = colors.HexColor("#0E7C70")
TECH_SOFT = colors.HexColor("#DDF3EF")
SUN = colors.HexColor("#FFC857")
PAPER = colors.HexColor("#F6F5FB")
SIDE_TEXT = colors.HexColor("#E9E8F7")
SIDE_MUTED = colors.HexColor("#ABA8D2")
WHITE = colors.white

EMAIL = "dprincipe.q@gmail.com"
PHONE = "+51 904 908 206"
LINKEDIN = "https://www.linkedin.com/in/leidy-diana-principe-quispe-8ba739131/"
GITHUB = "https://github.com/DinoDiana-98"
WHATSAPP = "https://wa.me/51904908206"

for name, file in {
    "Inter": "Inter-Regular.ttf", "Inter-Medium": "Inter-Medium.ttf",
    "Inter-SemiBold": "Inter-SemiBold.ttf", "Inter-Bold": "Inter-Bold.ttf",
    "Inter-Italic": "Inter-Italic.ttf", "Display": "InterDisplay-Bold.ttf",
}.items():
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-SemiBold",
                              italic="Inter-Italic", boldItalic="Inter-SemiBold")


def S(**kw):
    base = {"name": "s", "fontName": "Inter", "fontSize": 8.4, "leading": 11.8, "textColor": INK}
    base.update(kw)
    return ParagraphStyle(**base)


def para(c, text, style, x, top, width):
    """Dibuja un párrafo con su borde superior en `top`. Devuelve la altura."""
    p = Paragraph(text, style)
    _, h = p.wrap(width, 1000)
    p.drawOn(c, x, top - h)
    return h


def text(c, s, x, y, font="Inter", size=8, color=INK, align="left", spacing=0):
    c.setFont(font, size)
    c.setFillColor(color)
    if spacing:
        t = c.beginText(x, y)
        t.setFont(font, size)
        t.setCharSpace(spacing)
        if align == "right":
            t.setTextOrigin(x - width_of(s, font, size, spacing), y)
        t.textOut(s)
        t.setCharSpace(0)
        c.drawText(t)
        return
    {"left": c.drawString, "right": c.drawRightString, "center": c.drawCentredString}[align](x, y, s)


def width_of(s, font, size, spacing=0):
    return pdfmetrics.stringWidth(s, font, size) + spacing * len(s)


def label(c, s, x, y, color=ACCENT, size=7.2):
    """Título de sección en mayúsculas con espaciado."""
    text(c, s.upper(), x, y, "Inter-Bold", size, color, spacing=1.1)


QUESTIONS = {
    "Perfil": "¿Quién eres?",
    "Trayectoria 2016 — 2026": "¿Cómo ha sido tu recorrido?",
    "Experiencia": "¿Dónde has trabajado?",
    "Fortalezas demostradas": "¿Qué te hace diferente?",
    "Mi stack tecnológico": "¿Con qué tecnologías trabajas?",
    "Proyectos propios": "¿Qué estás construyendo?",
    "Otros trabajos y práctica": "¿Qué más has hecho?",
    "Cómo trabajo": "¿Cómo trabajas?",
}


def bubble(c, q, x, y, fill=INK):
    """Burbuja de chat con la pregunta del reclutador. Devuelve su ancho."""
    size = 7.6
    w = width_of(q, "Inter-Bold", size) + 16
    h = 15
    c.setFillColor(fill)
    c.roundRect(x, y - 4, w, h, 6, stroke=0, fill=1)
    c.rect(x, y - 4, 6, 6, stroke=0, fill=1)  # esquina de la "cola"
    p = c.beginPath()
    p.moveTo(x, y - 4)
    p.lineTo(x - 3, y - 7)
    p.lineTo(x + 6, y - 4)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    text(c, q, x + 8, y, "Inter-Bold", size, WHITE)
    return w


def section(c, s, x, y, width, color=ACCENT, line=LINE):
    q = QUESTIONS.get(s)
    if q:
        bw = bubble(c, q, x + 3, y)
        x, width = x + bw + 12, width - bw - 12
    label(c, s, x, y, color)
    tw = width_of(s.upper(), "Inter-Bold", 7.2, 1.1)
    c.setStrokeColor(line)
    c.setLineWidth(.6)
    c.line(x + tw + 8, y + 2.6, x + width, y + 2.6)


def logo(c, name, x, y, size):
    """Dibuja un logo centrado en una caja cuadrada (x, y = esquina inferior izquierda)."""
    img = ImageReader(str(LOGOS / f"{name}.png"))
    iw, ih = img.getSize()
    k = min(size / iw, size / ih)
    w, h = iw * k, ih * k
    c.drawImage(img, x + (size - w) / 2, y + (size - h) / 2, w, h, mask="auto")


def chip(c, s, x, y, fill=PAPER, stroke=LINE, color=INK_2, size=7, font="Inter-Medium", h=13):
    w = width_of(s, font, size) + 11
    c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
    c.setLineWidth(.5)
    c.roundRect(x, y, w, h, h / 2, stroke=1 if stroke is not None else 0, fill=1)
    text(c, s, x + 5.5, y + (h - size) / 2 + 1.2, font, size, color)
    return w


def link_area(c, url, x, y, w, h):
    c.linkURL(url, (x, y, x + w, y + h), relative=0, thickness=0)


def footer(c, page):
    c.setStrokeColor(LINE)
    c.setLineWidth(.5)
    c.line(M, 26, W - M, 26)
    text(c, "LEIDY DIANA PRINCIPE QUISPE  ·  CURRÍCULUM VITAE", M, 14, "Inter", 6.6, MUTED, spacing=.4)
    text(c, f"{page} / 2", W - M, 14, "Inter-SemiBold", 6.8, MUTED, "right")


# ====================================================================== datos
# (inicio, fin) como año decimal: año + (mes - 1) / 12
def ym(y, m):
    return y + (m - 1) / 12


EXPERIENCE = {
    "tech": [
        ("OCT 2026 — ACTUALIDAD", ym(2026, 10), ym(2027, 1), "Hoy",
         "Asistente de Archivo · funciones de sistemas y soporte", "Gerencia SAC",
         "Administro el Active Directory, implementé Wazuh para el monitoreo de seguridad y automaticé "
         "alertas a Slack. Programo en Java sobre Apache Tomcat y administro el servidor Ubuntu donde corre. "
         "Implemento la asistencia por biometría y notificaciones de WhatsApp."),
        ("MAR — SEP 2026", ym(2026, 3), ym(2026, 10), "SOLTECJS", "Programadora y analista de soporte", "SOLTECJS",
         "Apps de escritorio en C# y .NET 8 y sistemas web con PHP y Laravel sobre SQL Server. Soporte, "
         "automatización con Python y Playwright y pruebas de facturación electrónica."),
        ("NOV 2023 — ENE 2025", ym(2023, 11), ym(2025, 2), "Rolex", "Desarrolladora de software y soporte tecnológico",
         "Rolex Constructores SAC",
         "Implementé soluciones, brindé soporte tecnológico y desarrollé una app móvil con geolocalización "
         "para el control de asistencia."),
        ("JUL — OCT 2023", ym(2023, 7), ym(2023, 11), "Arqkon", "Diseñadora BIM", "Arqkon",
         "Diseñé planos para colegios del Bicentenario siguiendo estándares BIM internacionales."),
        ("JUN 2022 — FEB 2023", ym(2022, 6), ym(2023, 3), "UNT", "Prácticas preprofesionales de desarrollo web",
         "Universidad Nacional de Trujillo · Fac. de Enfermería",
         "Desarrollé el sitio web institucional, señalado como contribución para la acreditación SINEACE."),
    ],
    "people": [
        ("FEB 2020 — FEB 2021", ym(2020, 2), ym(2021, 3), "TIS", "Técnico en monitoreo de fraude",
         "Telefónica Ingeniería de Seguridad · TIS",
         "Verifiqué solicitudes y ventas, detecté errores e indicios de fraude y reporté hallazgos en la "
         "Jefatura de Prevención."),
        ("SEP 2019 — FEB 2020", ym(2019, 9), ym(2020, 2), "Tgestiona", "Digitadora", "Tgestiona · Movistar Te Ayuda",
         "Operé aplicaciones de servicios móviles y fijos (Atis, CMS y Gestel) y escalé incidencias masivas."),
        ("DIC 2016 — SEP 2017", ym(2016, 12), ym(2017, 10), "Teleatento", "Asesora de ventas y back office",
         "Teleatento · Movistar",
         "Promoví planes móviles por teléfono en Televentas Argentina con +Simple, Remedy y Equifax; "
         "luego apoyé el back office de Movistar fija."),
    ],
}


# ====================================================================== página 1
def hero(c):
    band_h = 214
    top = H
    c.setFillColor(INK)
    c.rect(0, top - band_h, W, band_h, stroke=0, fill=1)

    # Decoración: arcos concéntricos detrás de la foto
    cx, cy, r = W - M - 70, top - 100, 62
    c.saveState()
    p = c.beginPath()
    p.rect(0, top - band_h, W, band_h)
    c.clipPath(p, stroke=0, fill=0)
    c.setLineWidth(.8)
    for i, rr in enumerate((r + 22, r + 44, r + 68, r + 94, r + 122)):
        c.setStrokeColor(colors.Color(1, 1, 1, alpha=.10 - i * .016))
        c.circle(cx, cy, rr, stroke=1, fill=0)
    # puntos sobre los arcos
    c.setFillColor(ACCENT_LIGHT)
    c.circle(cx - r - 22, cy + 6, 2.6, stroke=0, fill=1)
    c.circle(cx + 30, cy - r - 44 + 2, 2.2, stroke=0, fill=1)
    c.setFillColor(SUN)
    c.circle(cx + r + 68 - 6, cy + 30, 2.4, stroke=0, fill=1)
    c.restoreState()

    # Foto circular con anillo
    c.setFillColor(ACCENT)
    c.circle(cx, cy, r + 4, stroke=0, fill=1)
    c.setFillColor(INK)
    c.circle(cx, cy, r + 1.6, stroke=0, fill=1)
    c.saveState()
    p = c.beginPath()
    p.circle(cx, cy, r)
    c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(str(PHOTO)), cx - r, cy - r, 2 * r, 2 * r)
    c.restoreState()
    # sello "abierta a oportunidades"
    bw = width_of("ABIERTA A OPORTUNIDADES", "Inter-Bold", 6.2, .3) + 26
    bx, by = cx - bw / 2, cy - r - 14
    c.setFillColor(colors.HexColor("#E7F1EA"))
    c.roundRect(bx, by, bw, 17, 8.5, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#2E7D4F"))
    c.circle(bx + 10, by + 8.5, 2.6, stroke=0, fill=1)
    text(c, "ABIERTA A OPORTUNIDADES", bx + 17, by + 5.8, "Inter-Bold", 6.2, INK, spacing=.3)

    # Burbuja de saludo sobre la foto
    hw = width_of("¡Hola! Soy Leidy Diana", "Inter-Bold", 7.6) + 40
    hx, hy = cx - r - 40, cy + r - 16
    c.setFillColor(WHITE)
    c.roundRect(hx, hy, hw, 19, 8, stroke=0, fill=1)
    c.rect(hx, hy, 8, 8, stroke=0, fill=1)
    text(c, "¡Hola! Soy Leidy Diana", hx + 9, hy + 6.4, "Inter-Bold", 7.6, INK)
    for i, col in enumerate((ACCENT, TECH, SUN)):
        c.setFillColor(col)
        c.circle(hx + hw - 22 + i * 6.5, hy + 9.5, 2.2, stroke=0, fill=1)

    # Textos
    x = M
    label(c, "Currículum vitae  ·  Trujillo, Perú", x, top - 44, ACCENT_LIGHT, 7)
    text(c, "Leidy Diana", x, top - 82, "Display", 34, WHITE)
    text(c, "Principe Quispe", x, top - 116, "Display", 34, ACCENT_LIGHT)
    text(c, "SISTEMAS Y SEGURIDAD  ·  SOPORTE TI  ·  DESARROLLO", x, top - 138, "Inter-SemiBold", 8.4,
         SIDE_TEXT, spacing=.5)
    para(c, "<i>Escucho para entender. Construyo para resolver.</i>",
         S(fontSize=9.5, leading=12, textColor=SIDE_MUTED), x, top - 146, 300)

    # Fila de contacto
    y = top - 186
    items = [(PHONE, WHATSAPP), (EMAIL, f"mailto:{EMAIL}"), ("LinkedIn", LINKEDIN), ("GitHub", GITHUB)]
    cx_ = x
    for s, url in items:
        w = chip(c, s, cx_, y, fill=colors.HexColor("#2C2862"), stroke=colors.HexColor("#47428A"),
                 color=WHITE, size=7.4, h=16)
        link_area(c, url, cx_, y, w, 16)
        cx_ += w + 6
    return top - band_h


def stats(c, y_top):
    items = [("8", "experiencias", "profesionales"), ("2", "productos propios", "en desarrollo"),
             ("36", "tecnologías", "y herramientas"), ("2016", "inicio de mi", "trayectoria")]
    gap = 8
    w = (W - 2 * M - 3 * gap) / 4
    h = 50
    y = y_top - h + 22  # se superpone a la banda superior
    for i, (num, a, b) in enumerate(items):
        x = M + i * (w + gap)
        c.setFillColor(colors.HexColor("#0000000F"))
        c.roundRect(x + 1, y - 2, w, h, 7, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setStrokeColor(LINE)
        c.setLineWidth(.6)
        c.roundRect(x, y, w, h, 7, stroke=1, fill=1)
        c.setFillColor(ACCENT if i % 2 == 0 else TECH)
        c.roundRect(x, y + h - 3, w, 3, 1.5, stroke=0, fill=1)
        text(c, num, x + 12, y + 15, "Display", 24, ACCENT if i % 2 == 0 else TECH)
        nx = x + 16 + width_of(num, "Display", 24)
        text(c, a, nx, y + 26, "Inter-Bold", 7.8, INK)
        text(c, b, nx, y + 16, "Inter", 7.4, MUTED)
    return y - 14


def profile(c, y):
    section(c, "Perfil", M, y, W - 2 * M)
    h = para(c, "Uno <b>la mirada de cliente y la técnica</b>: empecé en televentas, atención y prevención de fraude, "
                "y hoy trabajo en <b>sistemas, seguridad y desarrollo</b>: administro Active Directory y servidores Ubuntu, "
                "implementé Wazuh y automaticé alertas a Slack. Desarrollo en Java con Tomcat, C# y .NET 8, PHP y "
                "Laravel con SQL Server, y aplico "
                "Python y Playwright en automatización y pruebas. Combino escucha, orden y criterio técnico.",
             S(fontSize=8.9, leading=13), M, y - 9, W - 2 * M)
    return y - 9 - h - 16


def timeline(c, y):
    """Gráfico de trayectoria tipo Gantt, 2016 → 2027."""
    section(c, "Trayectoria 2016 — 2026", M, y, W - 2 * M)
    lane_label_w = 92
    x0, x1 = M + lane_label_w, W - M - 4
    y0, y1 = 2016, 2027
    sx = lambda v: x0 + (v - y0) / (y1 - y0) * (x1 - x0)
    top = y - 14
    lane_h = 30
    lanes = [("people", "Clientes y\noperación", ACCENT, ACCENT_SOFT),
             ("tech", "Tecnología y\ncalidad", TECH, TECH_SOFT)]
    # cuadrícula de años
    grid_bottom = top - 2 * lane_h - 6
    for yr in range(y0, y1 + 1):
        x = sx(yr)
        c.setStrokeColor(LINE)
        c.setLineWidth(.4)
        c.setDash(1.5, 2)
        c.line(x, top + 2, x, grid_bottom)
        c.setDash()
        if yr < y1:
            text(c, str(yr), x + (sx(yr + 1) - x) / 2, grid_bottom - 10, "Inter-SemiBold", 6.6, MUTED, "center")
    for i, (key, name, col, soft) in enumerate(lanes):
        ly = top - (i + 1) * lane_h
        c.setFillColor(soft)
        c.roundRect(M, ly + 4, x1 - M + 4, lane_h - 8, 4, stroke=0, fill=1)
        lines = name.split("\n")
        text(c, lines[0], M + 8, ly + lane_h / 2 + 1, "Inter-Bold", 7.2, col)
        text(c, lines[1], M + 8, ly + lane_h / 2 - 7.5, "Inter-Bold", 7.2, col)
        for _, start, end, short, *_ in EXPERIENCE[key]:
            bx, bw = sx(start), max(sx(end) - sx(start), 6)
            c.setFillColor(col)
            c.roundRect(bx, ly + 9, bw, lane_h - 18, (lane_h - 18) / 2, stroke=0, fill=1)
            fw = width_of(short, "Inter-Bold", 6.4)
            if fw + 8 < bw:
                text(c, short, bx + bw / 2, ly + lane_h / 2 - 2.3, "Inter-Bold", 6.4, WHITE, "center")
            elif short == "SOLTECJS":  # a la izquierda, para dejar sitio a "Hoy"
                text(c, short, bx + bw - 1, ly + lane_h - 4.5, "Inter-Bold", 6, col, "right")
            elif short == "Hoy":
                text(c, short, bx + 1, ly + lane_h - 4.5, "Inter-Bold", 6, col)
            else:
                text(c, short, bx + bw / 2, ly + lane_h - 4.5, "Inter-Bold", 6, col, "center")
    # flecha "de la conversación al producto"
    ax0, ax1, ay = sx(2017.9), sx(2022.3), top - 2 * lane_h - 22
    return grid_bottom - 26


def experience(c, y):
    section(c, "Experiencia", M, y, W - 2 * M)
    gap = 14
    col_w = (W - 2 * M - gap) / 2
    cols = [("tech", "TECNOLOGÍA Y CALIDAD", TECH, M), ("people", "CLIENTES Y OPERACIÓN", ACCENT, M + col_w + gap)]
    bottoms = []
    for key, title, color, x in cols:
        yy = y - 18
        c.setFillColor(color)
        c.circle(x + 3, yy + 2.6, 3, stroke=0, fill=1)
        label(c, title, x + 11, yy, color, 6.8)
        yy -= 12
        for date, _, _, _, role, company, detail in EXPERIENCE[key]:
            start = yy
            yy -= para(c, date, S(fontName="Inter-Bold", fontSize=6.8, leading=9, textColor=color), x + 10, yy, col_w - 10)
            yy -= para(c, role, S(fontName="Inter-Bold", fontSize=8.8, leading=11, textColor=INK), x + 10, yy - 1, col_w - 10) + 1
            yy -= para(c, company, S(fontName="Inter-Medium", fontSize=7.4, leading=9.6, textColor=MUTED), x + 10, yy, col_w - 10)
            yy -= para(c, detail, S(fontSize=7.8, leading=10.6, textColor=INK_2), x + 10, yy - 2, col_w - 10) + 2
            c.setStrokeColor(color)
            c.setLineWidth(2)
            c.line(x + 2.5, start + 1, x + 2.5, yy + 1)
            yy -= 9
        bottoms.append(yy)
    # mini bloque bajo la columna de clientes: herramientas de operación
    x = cols[1][3]
    yy = bottoms[1] - 2
    label(c, "Sistemas que manejé", x, yy, MUTED, 6.6)
    yy -= 17
    cx = x
    for s in ["Atis", "CMS", "Gestel", "+Simple", "Remedy", "Equifax"]:
        w = width_of(s, "Inter-Medium", 7) + 11
        if cx + w > x + col_w:
            cx, yy = x, yy - 17
        chip(c, s, cx, yy, fill=ACCENT_SOFT, stroke=None, color=INK_2)
        cx += w + 4
    return min(bottoms[0], yy)


def page_one(c):
    y = hero(c)
    y = stats(c, y)
    y = profile(c, y)
    y = timeline(c, y)
    experience(c, y)
    footer(c, 1)


# ====================================================================== página 2
STACK = [
    ("Desarrollo web", ACCENT, [("php", "PHP"), ("laravel", "Laravel"), ("javascript", "JavaScript"),
                               ("vite", "Vite"), ("tailwind", "Tailwind"), ("css", "CSS"), ("axios", "Axios")]),
    ("Tiempo real", ACCENT, [("echo", "Echo"), ("reverb", "Reverb"), ("pusher", "Pusher.js")]),
    ("Datos", TECH, [("mariadb", "MariaDB"), ("mysql", "MySQL"), ("sqlite", "SQLite"),
                     ("microsoftsqlserver", "SQL Server")]),
    ("Escritorio y backend", ACCENT, [("java", "Java"), ("tomcat", "Tomcat"), ("csharp", "C#"),
                                      ("dotnet", ".NET 8")]),
    ("Servidores y seguridad", TECH, [("ubuntu", "Ubuntu Server"), ("windows", "Windows Server"),
                                      ("AD", "Active Directory"), ("WZ", "Wazuh"), ("slack", "Slack")]),
    ("QA, automatización y DevOps", TECH, [("python", "Python"), ("playwright", "Playwright"), ("phpunit", "PHPUnit"),
                                          ("docker", "Docker"), ("compose", "Compose"),
                                          ("githubactions", "Actions"), ("git", "Git"),
                                          ("composer", "Composer"), ("npm", "npm")]),
]


def page_two_header(c):
    h = 44
    c.setFillColor(INK)
    c.rect(0, H - h, W, h, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(0, H - h - 2.5, W, 2.5, stroke=0, fill=1)
    text(c, "Leidy Diana Principe Quispe", M, H - 27, "Display", 13, WHITE)
    text(c, "STACK  ·  PROYECTOS  ·  CÓMO TRABAJO", W - M, H - 25.5, "Inter-SemiBold", 6.8, SIDE_MUTED,
         "right", spacing=.8)
    return H - h - 28


def stack(c, y):
    section(c, "Mi stack tecnológico", M, y, W - 2 * M)
    y -= 16
    tile, gap = 35, 6
    x = M
    row_y = y
    # Distribución: fila 1 = Desarrollo web + Tiempo real, fila 2 = Datos + QA/DevOps
    rows = [[STACK[0], STACK[2]], [STACK[1], STACK[5]], [STACK[3], STACK[4]]]
    for row in rows:
        x = M
        for title, color, items in row:
            # cada logo ocupa al menos el ancho de su nombre, para que no se pisen
            steps = [max(tile, width_of(n, "Inter-Medium", 6.4) + 4) for _, n in items]
            group_w = sum(steps) + gap * (len(items) - 1)
            c.setFillColor(color)
            c.circle(x + 2.5, row_y + 2.4, 2.5, stroke=0, fill=1)
            text(c, title, x + 9, row_y, "Inter-Bold", 7.4, INK)
            ty = row_y - 10 - tile
            cursor = x
            for i, (key, name) in enumerate(items):
                tx = cursor + (steps[i] - tile) / 2
                cursor += steps[i] + gap
                c.setFillColor(WHITE)
                c.setStrokeColor(LINE)
                c.setLineWidth(.6)
                c.roundRect(tx, ty, tile, tile, 7, stroke=1, fill=1)
                if key.isupper():  # sin logotipo oficial: iniciales
                    text(c, key, tx + tile / 2, ty + tile / 2 - 3.5, "Inter-Bold", 10, INK, "center")
                elif key == "phpunit":
                    logo(c, key, tx + 3, ty + 3, tile - 6)
                else:
                    logo(c, key, tx + 8, ty + 8, tile - 16)
                text(c, name, tx + tile / 2, ty - 9, "Inter-Medium", 6.4, INK_2, "center")
            x += group_w + 22
        row_y = ty - 28
    return row_y - 4


def project(c, x, y, w, kind, title, desc, focus_label, focus, logos, extra):
    h = 160
    c.setFillColor(WHITE)
    c.setStrokeColor(LINE)
    c.setLineWidth(.6)
    c.roundRect(x, y - h, w, h, 8, stroke=1, fill=1)
    c.setFillColor(ACCENT)
    c.roundRect(x, y - 3, w, 3, 1.5, stroke=0, fill=1)
    px = x + 14
    label(c, kind, px, y - 20, ACCENT, 6.4)
    text(c, title, px, y - 44, "Display", 21, INK)
    # estado
    sw = width_of("EN DESARROLLO", "Inter-Bold", 6.2, .3) + 22
    sx_ = x + w - 14 - sw
    c.setFillColor(colors.HexColor("#E7F1EA"))
    c.roundRect(sx_, y - 30, sw, 15, 7.5, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#2E7D4F"))
    c.circle(sx_ + 9, y - 22.5, 2.5, stroke=0, fill=1)
    text(c, "EN DESARROLLO", sx_ + 15, y - 25, "Inter-Bold", 6.2, INK, spacing=.3)
    yy = y - 54
    yy -= para(c, desc, S(fontSize=8.2, leading=11.6, textColor=INK_2), px, yy, w - 28) + 7
    label(c, focus_label, px, yy - 6, MUTED, 6)
    text(c, focus, px, yy - 17, "Inter-SemiBold", 8, INK)
    yy -= 32
    size, g = 17, 6
    for i, key in enumerate(logos):
        lx = px + i * (size + g)
        if key == "phpunit":
            logo(c, key, lx, yy - size - 2, size * 2)
        else:
            logo(c, key, lx, yy - size, size)
    text(c, extra, px, yy - size - 13, "Inter", 6.8, MUTED)
    return y - h


def projects(c, y):
    section(c, "Proyectos propios", M, y, W - 2 * M)
    gap = 12
    w = (W - 2 * M - gap) / 2
    b = project(c, M, y - 12, w, "Sistema de centro de atención", "José",
                "Organiza solicitudes y tickets con trazabilidad. Integra chat y actualizaciones en tiempo real.",
                "ENFOQUE", "Atención · tickets · seguimiento",
                ["php", "laravel", "javascript", "vite", "reverb", "pusher", "mariadb", "docker", "playwright",
                 "githubactions"],
                "+ Blade, Echo, MySQL, SQLite, Compose, PHPUnit, Composer, npm")
    project(c, M + w + gap, y - 12, w, "Producto propio de gestión", "NISSI",
            "Gestión de servicios, citas y disponibilidad. Usuarios, roles, procesos y pagos forman parte "
            "del alcance previsto.",
            "ALCANCE PREVISTO", "Servicios · citas · usuarios · pagos",
            ["php", "laravel", "javascript", "tailwind", "vite", "axios", "mariadb", "sqlite", "git"],
            "+ Blade, CSS, PHPUnit 12, Composer, npm")
    return b - 24


def strengths(c, y):
    section(c, "Fortalezas demostradas", M, y, W - 2 * M)
    items = [("01", "Escucha y comunicación", ACCENT,
              "Atendí consultas y promoví planes móviles por teléfono, explicando opciones y respondiendo dudas."),
             ("02", "Seguimiento con criterio", INK,
              "Verifiqué ventas y solicitudes, reporté indicios de fraude y escalé incidencias."),
             ("03", "Comprensión técnica", TECH,
              "Combino soporte, desarrollo y seguridad para entender a las personas y a sus sistemas.")]
    gap = 10
    w = (W - 2 * M - 2 * gap) / 3
    h = 74
    top = y - 12
    for i, (n, t, col, d) in enumerate(items):
        x = M + i * (w + gap)
        c.setFillColor(PAPER)
        c.roundRect(x, top - h, w, h, 8, stroke=0, fill=1)
        c.setFillColor(col)
        c.circle(x + 20, top - 20, 11, stroke=0, fill=1)
        text(c, n, x + 20, top - 23.2, "Inter-Bold", 8.4, WHITE, "center")
        text(c, t, x + 38, top - 23, "Inter-Bold", 8.6, INK)
        para(c, d, S(fontSize=7.6, leading=10.6, textColor=MUTED), x + 12, top - 38, w - 24)
    return top - h - 24


def other_work(c, y):
    section(c, "Otros trabajos y práctica", M, y, W - 2 * M)
    entries = [
        ("Wazuh y monitoreo de AD", "Eventos de seguridad, cambios y accesos indebidos con alertas a Slack (Gerencia SAC).",
         "En uso", None),
        ("Java en Tomcat sobre Ubuntu", "Desarrollo y administración del servidor y del servicio (Gerencia SAC).",
         "Experiencia aplicada", None),
        ("Asistencia por biometría", "Marcaciones, validaciones y reportes para personal (Gerencia SAC).",
         "Experiencia aplicada", None),
        ("Notificaciones de WhatsApp", "Proceso automático a mi cargo de punta a punta (Gerencia SAC).",
         "Experiencia aplicada", None),
        ("Pipeline DevSecOps", "Seguridad en CI/CD con GitHub Actions, Gitleaks, Bandit y Trivy.",
         "Ver repositorio ↗", "https://github.com/DinoDiana-98/devsecops-security-pipeline"),
        ("Sitio de la Facultad de Enfermería", "Desarrollo web institucional durante mis prácticas en la UNT.",
         "Ver sitio ↗", "https://dinodiana-98.github.io/facenf/"),
        ("Aplicación móvil de asistencia", "Solución con geolocalización en Rolex Constructores SAC.",
         "Experiencia aplicada", None),
        ("Laboratorio OWASP Top 10", "Análisis de vulnerabilidades y reporte técnico.", "Práctica", None),
        ("CINAPRI EDU", "Contenido educativo sobre prevención de estafas y ciberhigiene.",
         "Ver canal ↗", "https://www.tiktok.com/@cinapri.pq"),
    ]
    yy = y - 20
    for i, (t, d, l, url) in enumerate(entries, 1):
        text(c, f"{i:02d}", M, yy - 1, "Inter-Bold", 7.6, ACCENT)
        text(c, t, M + 22, yy, "Inter-Bold", 8.2, INK)
        text(c, d, M + 22 + width_of(t, "Inter-Bold", 8.2) + 8, yy, "Inter", 7.6, MUTED)
        text(c, l, W - M, yy, "Inter-SemiBold", 7.4, ACCENT if url else MUTED, "right")
        if url:
            lw = width_of(l, "Inter-SemiBold", 7.4)
            link_area(c, url, W - M - lw, yy - 3, lw, 12)
        if i < len(entries):
            c.setStrokeColor(LINE)
            c.setLineWidth(.5)
            c.line(M, yy - 7, W - M, yy - 7)
        yy -= 15.5
    return yy - 8


def cta(c, y):
    h = 74
    c.setFillColor(INK)
    c.roundRect(M, y - h, W - 2 * M, h, 10, stroke=0, fill=1)
    c.saveState()
    p = c.beginPath()
    p.roundRect(M, y - h, W - 2 * M, h, 10)
    c.clipPath(p, stroke=0, fill=0)
    c.setLineWidth(.8)
    for i, rr in enumerate((40, 70, 100)):
        c.setStrokeColor(colors.Color(1, 1, 1, alpha=.10 - i * .025))
        c.circle(W - M - 20, y - h + 10, rr, stroke=1, fill=0)
    c.restoreState()
    c.setFillColor(ACCENT)
    c.rect(M, y - h, 4, h, stroke=0, fill=1)
    text(c, "¿Conversamos?", M + 20, y - 30, "Display", 19, WHITE)
    para(c, "Si mi perfil encaja con tu equipo, estaré encantada de conversar.",
         S(fontSize=8.4, leading=12, textColor=SIDE_TEXT), M + 20, y - 40, 250)
    rx = W - M - 20
    for i, (s, url, col) in enumerate([(EMAIL, f"mailto:{EMAIL}", WHITE), (PHONE, WHATSAPP, WHITE),
                                       ("LinkedIn ↗   GitHub ↗", None, SUN)]):
        yy = y - 26 - i * 14
        text(c, s, rx, yy, "Inter-SemiBold", 8.6, col, "right")
        if url:
            sw = width_of(s, "Inter-SemiBold", 8.6)
            link_area(c, url, rx - sw, yy - 3, sw, 12)
    yy = y - 26 - 2 * 14
    gw = width_of("GitHub ↗", "Inter-SemiBold", 8.6)
    lw = width_of("LinkedIn ↗   GitHub ↗", "Inter-SemiBold", 8.6)
    link_area(c, GITHUB, rx - gw, yy - 3, gw, 12)
    link_area(c, LINKEDIN, rx - lw, yy - 3, lw - gw - 10, 12)


def process(c, y):
    """Cómo trabajo: cuatro pasos en una sola fila."""
    section(c, "Cómo trabajo", M, y, W - 2 * M)
    steps = [("01", "Escuchar", ACCENT), ("02", "Ordenar", INK), ("03", "Construir", TECH), ("04", "Comprobar", ACCENT)]
    arrow = 16
    w = (W - 2 * M - 3 * arrow) / 4
    h = 24
    top = y - 12
    for i, (n, t, col) in enumerate(steps):
        x = M + i * (w + arrow)
        c.setFillColor(PAPER)
        c.roundRect(x, top - h, w, h, 12, stroke=0, fill=1)
        c.setFillColor(col)
        c.circle(x + 13, top - h / 2, 8, stroke=0, fill=1)
        text(c, n, x + 13, top - h / 2 - 2.6, "Inter-Bold", 7, WHITE, "center")
        text(c, t, x + 27, top - h / 2 - 3, "Inter-Bold", 8.6, INK)
        if i < len(steps) - 1:
            ax, ay = x + w + 4, top - h / 2
            c.setFillColor(ACCENT_LIGHT)
            pth = c.beginPath()
            pth.moveTo(ax, ay + 5)
            pth.lineTo(ax + arrow - 8, ay)
            pth.lineTo(ax, ay - 5)
            pth.close()
            c.drawPath(pth, stroke=0, fill=1)
    return top - h - 18


def page_two(c):
    y = page_two_header(c)
    y = stack(c, y)
    y = projects(c, y)
    y = other_work(c, y)
    y = process(c, y)
    cta(c, 36 + 74 + 8)
    footer(c, 2)


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = Canvas(str(OUT), pagesize=A4)
    c.setTitle("Currículum Vitae - Leidy Diana Principe Quispe")
    c.setAuthor("Leidy Diana Principe Quispe")
    c.setSubject("Desarrollo de software, soporte técnico y QA")
    c.setKeywords("Leidy Diana Principe Quispe, CV, PHP, Laravel, QA, soporte, Trujillo")
    c.setCreator("build_cv_pdf.py")
    page_one(c)
    c.showPage()
    page_two(c)
    c.showPage()
    c.save()
    print(OUT)


if __name__ == "__main__":
    build()
