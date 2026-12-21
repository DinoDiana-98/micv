"""Genera el CV en PDF de Leidy Diana Principe Quispe.

Uso:  python build_cv_pdf.py
Requiere: reportlab (pip install reportlab)

Las fuentes Inter (licencia OFL) están en assets/fonts, así que el resultado
es el mismo en Windows, macOS o Linux.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Flowable, Frame, FrameBreak,
                                KeepTogether, NextPageTemplate, PageTemplate, Paragraph, Spacer,
                                Table, TableStyle)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output" / "pdf" / "CV_Leidy_Diana_Principe_Quispe.pdf"
PHOTO = ROOT / "img1.jpeg"
FONTS = ROOT / "assets" / "fonts"
PAGE_W, PAGE_H = A4

# Paleta (misma identidad que el portafolio web)
INK = colors.HexColor("#182832")
INK_2 = colors.HexColor("#22363F")
MUTED = colors.HexColor("#5C6B73")
LINE = colors.HexColor("#DCE1DF")
ACCENT = colors.HexColor("#A85635")
ACCENT_LIGHT = colors.HexColor("#E3A383")
ACCENT_SOFT = colors.HexColor("#F4E7DE")
PAPER = colors.HexColor("#F7F6F2")
SIDE_TEXT = colors.HexColor("#E8ECEA")
SIDE_MUTED = colors.HexColor("#9DADB3")
WHITE = colors.white

# Datos de contacto
EMAIL = "dprincipe.q@gmail.com"
PHONE = "+51 904 908 206"
LINKEDIN = "https://www.linkedin.com/in/leidy-diana-principe-quispe-8ba739131/"
GITHUB = "https://github.com/DinoDiana-98"
WHATSAPP = "https://wa.me/51904908206"

# Geometría
SIDEBAR_W = 64 * mm
SIDE_PAD = 7 * mm
MAIN_PAD = 11 * mm
FOOTER_H = 12 * mm
PHOTO_D = 38 * mm


# ---------------------------------------------------------------- fuentes
for name, file in {
    "Inter": "Inter-Regular.ttf",
    "Inter-Medium": "Inter-Medium.ttf",
    "Inter-SemiBold": "Inter-SemiBold.ttf",
    "Inter-Bold": "Inter-Bold.ttf",
    "Inter-Italic": "Inter-Italic.ttf",
    "InterDisplay-Bold": "InterDisplay-Bold.ttf",
}.items():
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-SemiBold",
                              italic="Inter-Italic", boldItalic="Inter-SemiBold")

# ---------------------------------------------------------------- estilos
STYLES = {}


def style(name, **kw):
    base = {"fontName": "Inter", "fontSize": 8.6, "leading": 12.2, "textColor": INK}
    base.update(kw)
    STYLES[name] = ParagraphStyle(name, **base)


style("name", fontName="InterDisplay-Bold", fontSize=25, leading=27, textColor=INK)
style("nameAccent", fontName="InterDisplay-Bold", fontSize=25, leading=28, textColor=ACCENT)
style("headline", fontName="Inter-SemiBold", fontSize=9, leading=12, textColor=MUTED, spaceBefore=5)
style("section", fontName="Inter-Bold", fontSize=8.2, leading=10, textColor=ACCENT)
style("body", fontSize=8.9, leading=13, textColor=INK)
style("highlightTitle", fontName="Inter-Bold", fontSize=8.6, leading=11, textColor=INK)
style("highlightText", fontSize=7.6, leading=10.4, textColor=MUTED)
style("date", fontName="Inter-SemiBold", fontSize=7.4, leading=9.5, textColor=ACCENT)
style("job", fontName="Inter-Bold", fontSize=9.6, leading=12.2, textColor=INK)
style("company", fontName="Inter-Medium", fontSize=8, leading=10.6, textColor=MUTED, spaceAfter=2)
style("bullet", fontSize=8.2, leading=11.1, textColor=INK_2, leftIndent=9, bulletIndent=0,
      bulletFontName="Inter-Bold", bulletColor=ACCENT, bulletFontSize=8.3)
style("sideTitle", fontName="Inter-Bold", fontSize=7.6, leading=9.5, textColor=ACCENT_LIGHT)
style("sideLabel", fontName="Inter-SemiBold", fontSize=6.6, leading=8.4, textColor=SIDE_MUTED)
style("sideText", fontSize=8, leading=11, textColor=SIDE_TEXT)
style("sideLink", fontName="Inter-Medium", fontSize=8, leading=11, textColor=WHITE)
style("projectKind", fontName="Inter-Bold", fontSize=6.8, leading=9, textColor=ACCENT)
style("projectTitle", fontName="InterDisplay-Bold", fontSize=18, leading=21, textColor=INK)
style("projectText", fontSize=8.4, leading=12, textColor=INK_2)
style("projectLabel", fontName="Inter-Bold", fontSize=6.6, leading=9, textColor=MUTED)
style("projectFocus", fontName="Inter-Medium", fontSize=8.2, leading=11, textColor=INK)
style("strengthNum", fontName="InterDisplay-Bold", fontSize=17, leading=19, textColor=ACCENT)
style("strengthTitle", fontName="Inter-Bold", fontSize=9, leading=11.5, textColor=INK, spaceBefore=3)
style("strengthText", fontSize=7.9, leading=11, textColor=MUTED)
style("workNum", fontName="Inter-Bold", fontSize=8, leading=10, textColor=ACCENT)
style("workTitle", fontName="Inter-Bold", fontSize=8.7, leading=11, textColor=INK)
style("workText", fontSize=7.9, leading=10.8, textColor=MUTED)
style("workLink", fontName="Inter-SemiBold", fontSize=7.6, leading=10, textColor=ACCENT, alignment=2)
style("ctaTitle", fontName="InterDisplay-Bold", fontSize=17, leading=20, textColor=WHITE)
style("ctaText", fontSize=8.4, leading=12, textColor=SIDE_TEXT)
style("ctaLinks", fontName="Inter-SemiBold", fontSize=8.4, leading=13, textColor=WHITE, alignment=2)


def P(text, name, **kw):
    if kw:
        return Paragraph(text, ParagraphStyle(name + "_x", parent=STYLES[name], **kw))
    return Paragraph(text, STYLES[name])


def link(url, text, color="#A85635"):
    return f"<link href='{url}' color='{color}'>{text}</link>"


# ---------------------------------------------------------------- flowables propios
class SectionTitle(Flowable):
    """Título de sección: etiqueta en mayúsculas + línea fina hasta el borde."""

    def __init__(self, text, dark=False, space_before=12, space_after=7):
        super().__init__()
        self.text = text.upper()
        self.dark = dark
        self.spaceBefore = space_before
        self.spaceAfter = space_after

    def wrap(self, aw, ah):
        self.width = aw
        return aw, 11

    def draw(self):
        c = self.canv
        font, size = "Inter-Bold", 7.8 if self.dark else 8.2
        c.setFont(font, size)
        c.setFillColor(ACCENT_LIGHT if self.dark else ACCENT)
        c.drawString(0, 2, self.text)
        tw = pdfmetrics.stringWidth(self.text, font, size) + c._charSpace
        c.setStrokeColor(colors.HexColor("#3A4E57") if self.dark else LINE)
        c.setLineWidth(.6)
        c.line(tw + 7, 5, self.width, 5)


class Chips(Flowable):
    """Etiquetas redondeadas que se acomodan en varias líneas."""

    def __init__(self, items, dark=False, size=7.4, pad_x=5.5, pad_y=3.2, gap=3.6):
        super().__init__()
        self.items = items
        self.dark = dark
        self.size = size
        self.pad_x, self.pad_y, self.gap = pad_x, pad_y, gap
        self.font = "Inter-Medium"

    def _layout(self, aw):
        h = self.size + 2 * self.pad_y
        rows, x, y = [], 0, 0
        for item in self.items:
            w = pdfmetrics.stringWidth(item, self.font, self.size) + 2 * self.pad_x
            if x and x + w > aw:
                x, y = 0, y + h + self.gap
            rows.append((item, x, y, w))
            x += w + self.gap
        return rows, y + h, h

    def wrap(self, aw, ah):
        self.rows, self.height, self.chip_h = self._layout(aw)
        self.width = aw
        return aw, self.height

    def draw(self):
        c = self.canv
        if self.dark:
            fill, stroke, text = colors.HexColor("#2A3F49"), colors.HexColor("#3B525C"), SIDE_TEXT
        else:
            fill, stroke, text = PAPER, LINE, INK_2
        for item, x, y, w in self.rows:
            top = self.height - y
            c.setFillColor(fill)
            c.setStrokeColor(stroke)
            c.setLineWidth(.5)
            c.roundRect(x, top - self.chip_h, w, self.chip_h, self.chip_h / 2, stroke=1, fill=1)
            c.setFillColor(text)
            c.setFont(self.font, self.size)
            c.drawString(x + self.pad_x, top - self.chip_h + self.pad_y + 1.1, item)


class TimelineItem(Flowable):
    """Entrada de experiencia con punto y línea de tiempo a la izquierda."""

    GUTTER = 15

    def __init__(self, date, title, company, bullets, last=False):
        super().__init__()
        self.parts = [P(date, "date"), P(title, "job"), P(company, "company")]
        self.parts += [P(b, "bullet", bulletText="•") for b in bullets]
        self.last = last

    def wrap(self, aw, ah):
        self.width = aw
        inner = aw - self.GUTTER
        self.sizes = [p.wrap(inner, ah) for p in self.parts]
        self.height = sum(h for _, h in self.sizes) + (0 if self.last else 7)
        return aw, self.height

    def draw(self):
        c = self.canv
        top = self.height
        # línea vertical
        c.setStrokeColor(LINE)
        c.setLineWidth(1.1)
        if not self.last:
            c.line(4, top - 10, 4, -1)
        # punto
        c.setFillColor(WHITE)
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.6)
        c.circle(4, top - 4.5, 3.1, stroke=1, fill=1)
        y = top
        for p, (_, h) in zip(self.parts, self.sizes):
            y -= h
            p.drawOn(c, self.GUTTER, y)


class ContactLine(Flowable):
    """Línea de contacto del panel lateral con un marcador de color."""

    def __init__(self, label, para):
        super().__init__()
        self.label = P(label, "sideLabel")
        self.para = para

    def wrap(self, aw, ah):
        self.width = aw
        _, h1 = self.label.wrap(aw - 9, ah)
        _, h2 = self.para.wrap(aw - 9, ah)
        self.h1, self.h2 = h1, h2
        self.height = h1 + h2 + 5
        return aw, self.height

    def draw(self):
        c = self.canv
        c.setFillColor(ACCENT)
        c.rect(0, self.height - self.h1 - self.h2 + 1, 2, self.h1 + self.h2 - 2, stroke=0, fill=1)
        self.label.drawOn(c, 9, self.height - self.h1)
        self.para.drawOn(c, 9, self.height - self.h1 - self.h2)


# ---------------------------------------------------------------- dibujo de páginas
def draw_footer(c, left, right):
    c.setStrokeColor(LINE)
    c.setLineWidth(.5)
    c.line(left, FOOTER_H - 2, right, FOOTER_H - 2)
    c.setFont("Inter", 6.8)
    c.setFillColor(MUTED)
    c.drawString(left, FOOTER_H - 11, "LEIDY DIANA PRINCIPE QUISPE  ·  CURRÍCULUM VITAE")
    c.drawRightString(right, FOOTER_H - 11, f"{c.getPageNumber()} / 2")


def first_page(c, doc):
    c.saveState()
    # Panel lateral
    c.setFillColor(INK)
    c.rect(0, 0, SIDEBAR_W, PAGE_H, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(SIDEBAR_W - 2.2, 0, 2.2, PAGE_H, stroke=0, fill=1)
    # Foto circular con anillo
    cx, cy, r = SIDEBAR_W / 2 - 1, PAGE_H - 13 * mm - PHOTO_D / 2, PHOTO_D / 2
    c.setFillColor(ACCENT)
    c.circle(cx, cy, r + 3.2, stroke=0, fill=1)
    c.setFillColor(INK)
    c.circle(cx, cy, r + 1.4, stroke=0, fill=1)
    path = c.beginPath()
    path.circle(cx, cy, r)
    c.clipPath(path, stroke=0, fill=0)
    c.drawImage(ImageReader(str(PHOTO)), cx - r, cy - r, PHOTO_D, PHOTO_D)
    c.restoreState()
    c.saveState()
    # Pie solo en la zona principal
    draw_footer(c, SIDEBAR_W + MAIN_PAD, PAGE_W - MAIN_PAD)
    c.restoreState()


def later_pages(c, doc):
    c.saveState()
    # Banda superior
    band = 17 * mm
    c.setFillColor(INK)
    c.rect(0, PAGE_H - band, PAGE_W, band, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(0, PAGE_H - band - 2, PAGE_W, 2, stroke=0, fill=1)
    c.setFont("InterDisplay-Bold", 12)
    c.setFillColor(WHITE)
    c.drawString(MAIN_PAD, PAGE_H - band / 2 - 4, "Leidy Diana Principe Quispe")
    c.setFont("Inter-Medium", 7.4)
    c.setFillColor(SIDE_MUTED)
    c.drawRightString(PAGE_W - MAIN_PAD, PAGE_H - band / 2 - 2.6,
                      "PROYECTOS  ·  FORTALEZAS  ·  TRABAJOS APLICADOS")
    draw_footer(c, MAIN_PAD, PAGE_W - MAIN_PAD)
    c.restoreState()


# ---------------------------------------------------------------- contenido
def sidebar_story(width):
    s = [Spacer(1, PHOTO_D + 13 * mm)]
    s += [SectionTitle("Contacto", dark=True, space_before=0)]
    s += [
        ContactLine("UBICACIÓN", P("Trujillo, Perú", "sideText")),
        ContactLine("TELÉFONO / WHATSAPP", P(link(WHATSAPP, PHONE, "#FFFFFF"), "sideLink")),
        ContactLine("CORREO", P(link(f"mailto:{EMAIL}", EMAIL, "#FFFFFF"), "sideLink")),
        ContactLine("LINKEDIN", P(link(LINKEDIN, "leidy-diana-principe-quispe", "#FFFFFF"), "sideLink")),
        ContactLine("GITHUB", P(link(GITHUB, "github.com/DinoDiana-98", "#FFFFFF"), "sideLink")),
    ]
    s += [SectionTitle("Competencias", dark=True),
          Chips(["Desarrollo web", "Soporte a usuarios", "QA y pruebas", "Automatización",
                 "Bases de datos", "Atención al cliente", "Televentas", "Prevención de fraude",
                 "Escalamiento de incidencias", "Seguimiento"], dark=True)]
    groups = [
        ("DESARROLLO WEB", ["PHP 8.3", "Laravel 13", "JavaScript", "Blade", "Vite", "Tailwind CSS"]),
        ("BASES DE DATOS", ["MariaDB", "MySQL", "SQLite", "SQL Server"]),
        ("QA Y DEVOPS", ["Python", "Playwright", "PHPUnit", "Docker", "GitHub Actions", "Git"]),
        ("SISTEMAS DE OPERACIÓN", ["Atis", "CMS", "Gestel", "+Simple", "Remedy", "Equifax"]),
    ]
    s += [SectionTitle("Tecnologías", dark=True)]
    for i, (label, items) in enumerate(groups):
        s += [P(label, "sideLabel", spaceBefore=0 if i == 0 else 7, spaceAfter=4), Chips(items, dark=True)]
    s += [SectionTitle("Busco aportar en", dark=True),
          P("Prospección y seguimiento de servicios tecnológicos, soporte, QA y desarrollo web.",
            "sideText")]
    return s


def header_block():
    return [
        P("Leidy Diana", "name"),
        P("Principe Quispe", "nameAccent"),
        P("DESARROLLO DE SOFTWARE  ·  SOPORTE TÉCNICO  ·  QA", "headline", textColor=INK_2),
        Spacer(1, 3),
        P("<i>Escucho para entender. Construyo para resolver.</i>", "body", textColor=MUTED),
    ]


def highlights(width):
    items = [
        ("Desarrollo y soporte", "PHP, Laravel y bases de datos, con soporte directo a usuarios."),
        ("Calidad de software", "Pruebas de facturación electrónica y automatización con Python y Playwright."),
        ("Clientes y operación", "Televentas, back office y prevención de fraude para Movistar y TIS."),
    ]
    gap = 6
    col = (width - 2 * gap) / 3
    cells = [[P(t, "highlightTitle"), Spacer(1, 2), P(d, "highlightText")] for t, d in items]
    t = Table([[cells[0], "", cells[1], "", cells[2]]], colWidths=[col, gap, col, gap, col])
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
          ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
          ("LEFTPADDING", (1, 0), (1, 0), 0), ("LEFTPADDING", (3, 0), (3, 0), 0),
          ("RIGHTPADDING", (1, 0), (1, 0), 0), ("RIGHTPADDING", (3, 0), (3, 0), 0)]
    for col_i in (0, 2, 4):
        st += [("BACKGROUND", (col_i, 0), (col_i, 0), PAPER),
               ("LINEABOVE", (col_i, 0), (col_i, 0), 2, ACCENT)]
    t.setStyle(TableStyle(st))
    return t


EXPERIENCE = [
    ("MAR 2026 — SEP 2026", "Programadora y analista de soporte", "SOLTECJS", [
        "Desarrollo web con PHP y Laravel y trabajo con bases de datos.",
        "Soporte a usuarios en el uso de los sistemas.",
        "Apoyo en las pruebas de facturación electrónica.",
        "Automatización con Python y Playwright.",
    ]),
    ("NOV 2023 — ENE 2025", "Desarrolladora de software y soporte tecnológico", "Rolex Constructores SAC", [
        "Implementé soluciones y brindé soporte tecnológico.",
        "Desarrollé una aplicación móvil con geolocalización para el control de asistencia.",
    ]),
    ("JUL 2023 — OCT 2023", "Diseñadora BIM", "Arqkon", [
        "Diseñé planos para colegios del Bicentenario siguiendo estándares BIM internacionales.",
    ]),
    ("JUN 2022 — FEB 2023", "Prácticas preprofesionales de desarrollo web",
     "Universidad Nacional de Trujillo · Facultad de Enfermería", [
        "Desarrollé el sitio web institucional, señalado como una contribución para la acreditación SINEACE.",
    ]),
    ("FEB 2020 — FEB 2021", "Técnico en monitoreo de fraude", "Telefónica Ingeniería de Seguridad · TIS", [
        "Verifiqué solicitudes y ventas en la Jefatura de Prevención.",
        "Detecté errores e indicios de fraude y reporté hallazgos para proteger a clientes y empresa.",
    ]),
    ("SEP 2019 — FEB 2020", "Digitadora", "Tgestiona · Movistar Te Ayuda", [
        "Operé aplicaciones de servicios móviles y fijos: Atis, CMS y Gestel.",
        "Escalé incidencias masivas.",
    ]),
    ("DIC 2016 — SEP 2017", "Asesora de ventas y back office", "Teleatento · Movistar", [
        "Promoví planes móviles por teléfono en Televentas Argentina y resolví consultas con +Simple, Remedy y Equifax.",
        "Apoyé la operación de Movistar fija en back office.",
    ]),
]


def main_story(width):
    s = header_block()
    s += [SectionTitle("Perfil profesional", space_before=10),
          P("Profesional con experiencia en <b>desarrollo web, soporte a usuarios y calidad de software</b>, "
            "y una base sólida en <b>atención, ventas, operaciones y prevención de fraude</b>. "
            "Trabajo con PHP, Laravel y bases de datos, y aplico Python y Playwright en automatización. "
            "Combino escucha, orden y criterio técnico para entender tanto a las personas como a los "
            "sistemas que utilizan.", "body"),
          Spacer(1, 7), highlights(width)]
    s += [SectionTitle("Experiencia profesional", space_before=11, space_after=7)]
    for i, (date, title, company, bullets) in enumerate(EXPERIENCE):
        s.append(TimelineItem(date, title, company, bullets, last=i == len(EXPERIENCE) - 1))
    return s


def tech_line(items):
    return Chips(items, size=7, pad_x=5, pad_y=2.8, gap=3.2)


def project_card(kind, title, text, focus_label, focus, tech, width):
    pill_w = pdfmetrics.stringWidth("●  EN DESARROLLO", "Inter-Bold", 6.6) + 14
    status = Table([[P("<font color='#2E7D4F'>●</font>  EN DESARROLLO", "projectLabel", textColor=INK_2)]],
                   colWidths=[pill_w],
                   style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E7F1EA")),
                                     ("LEFTPADDING", (0, 0), (-1, -1), 6),
                                     ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                                     ("TOPPADDING", (0, 0), (-1, -1), 2),
                                     ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]), hAlign="LEFT")
    content = [
        P(kind, "projectKind"), P(title, "projectTitle", spaceBefore=2, spaceAfter=4), status, Spacer(1, 7),
        P(text, "projectText"), Spacer(1, 8),
        P(focus_label, "projectLabel"), P(focus, "projectFocus", spaceAfter=7),
        P("TECNOLOGÍAS", "projectLabel", spaceAfter=4), tech_line(tech),
    ]
    t = Table([[content]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), WHITE), ("BOX", (0, 0), (-1, -1), .6, LINE),
        ("LINEABOVE", (0, 0), (-1, 0), 2.4, ACCENT), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 13), ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 13), ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ]))
    return t


def projects(width):
    gap = 10
    col = (width - gap) / 2
    jose = project_card(
        "SISTEMA DE CENTRO DE ATENCIÓN", "José",
        "Organiza solicitudes y tickets con trazabilidad. Integra chat y actualizaciones en tiempo real.",
        "ENFOQUE", "Atención · tickets · seguimiento",
        ["PHP 8.3+", "Laravel 13", "Blade", "JavaScript", "Vite", "Laravel Echo", "Laravel Reverb",
         "Pusher.js", "MariaDB", "MySQL", "SQLite", "Docker", "Docker Compose", "PHPUnit",
         "Playwright", "GitHub Actions", "Composer", "npm"], col)
    nissi = project_card(
        "PRODUCTO PROPIO DE GESTIÓN", "NISSI",
        "Gestión de servicios, citas y disponibilidad. Usuarios, roles, procesos y pagos forman parte "
        "del alcance previsto.",
        "ALCANCE PREVISTO", "Servicios · citas · usuarios · pagos",
        ["PHP 8.3", "Laravel 13", "Blade", "JavaScript", "Tailwind CSS 4", "CSS", "Axios", "Vite 7",
         "Git", "MariaDB", "SQLite", "PHPUnit 12", "Composer", "npm"], col)
    t = Table([[jose, "", nissi]], colWidths=[col, gap, col])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def strengths(width):
    items = [
        ("01", "Escucha y comunicación",
         "Atendí consultas y promoví planes móviles por teléfono, explicando opciones y respondiendo dudas de clientes."),
        ("02", "Seguimiento con criterio",
         "Verifiqué ventas y solicitudes, reporté indicios de fraude y escalé incidencias para proteger la experiencia del cliente."),
        ("03", "Comprensión técnica",
         "Combino soporte, desarrollo y QA para entender tanto a las personas como a los sistemas que utilizan."),
    ]
    gap = 8
    col = (width - 2 * gap) / 3
    cells = [[P(n, "strengthNum"), P(t, "strengthTitle"), Spacer(1, 3), P(d, "strengthText")]
             for n, t, d in items]
    t = Table([[cells[0], "", cells[1], "", cells[2]]], colWidths=[col, gap, col, gap, col])
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
          ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 12)]
    for i in (0, 2, 4):
        st.append(("BACKGROUND", (i, 0), (i, 0), PAPER))
    t.setStyle(TableStyle(st))
    return t


def other_work(width):
    entries = [
        ("Pipeline DevSecOps", "Seguridad en CI/CD con GitHub Actions, Gitleaks, Bandit y Trivy.",
         link("https://github.com/DinoDiana-98/devsecops-security-pipeline", "Ver repositorio ↗")),
        ("Sitio de la Facultad de Enfermería", "Desarrollo web institucional durante mis prácticas en la UNT.",
         link("https://dinodiana-98.github.io/facenf/", "Ver sitio ↗")),
        ("Aplicación móvil de asistencia", "Solución con geolocalización desarrollada en Rolex Constructores SAC.",
         "<font color='#5C6B73'>Experiencia aplicada</font>"),
        ("Laboratorio OWASP Top 10", "Análisis de vulnerabilidades y reporte técnico.",
         "<font color='#5C6B73'>Práctica</font>"),
        ("CINAPRI EDU", "Contenido educativo sobre prevención de estafas y ciberhigiene.",
         link("https://www.tiktok.com/@cinapri.pq", "Ver canal ↗")),
    ]
    rows = [[P(f"{i:02d}", "workNum"), [P(t, "workTitle"), P(d, "workText")], P(l, "workLink")]
            for i, (t, d, l) in enumerate(entries, 1)]
    t = Table(rows, colWidths=[24, width - 24 - 92, 92])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("VALIGN", (0, 0), (0, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (0, -1), 8),
        ("LINEBELOW", (0, 0), (-1, -2), .5, LINE),
    ]))
    return t


def call_to_action(width):
    left = [P("¿Conversamos?", "ctaTitle"), Spacer(1, 4),
            P("Me interesa colaborar en prospección, atención, soporte y proyectos digitales. "
              "Si mi perfil encaja con tu equipo, estaré encantada de conversar.", "ctaText")]
    right = P(f"{link(f'mailto:{EMAIL}', EMAIL, '#FFFFFF')}<br/>"
              f"{link(WHATSAPP, PHONE, '#FFFFFF')}<br/>"
              f"{link(LINKEDIN, 'LinkedIn ↗', '#E3A383')}   {link(GITHUB, 'GitHub ↗', '#E3A383')}", "ctaLinks")
    t = Table([[left, right]], colWidths=[width * .6, width * .4])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), INK), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBEFORE", (0, 0), (0, 0), 3, ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 16), ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 15), ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
    ]))
    return t


def page_two(width):
    return [
        SectionTitle("Proyectos propios", space_before=0, space_after=9), projects(width),
        SectionTitle("Fortalezas demostradas", space_before=16, space_after=9), strengths(width),
        SectionTitle("Otros trabajos y práctica", space_before=16, space_after=4), other_work(width),
        Spacer(1, 16), KeepTogether(call_to_action(width)),
    ]


# ---------------------------------------------------------------- armado
def build():
    if not PHOTO.is_file():
        raise FileNotFoundError(PHOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)

    doc = BaseDocTemplate(
        str(OUT), pagesize=A4, leftMargin=0, rightMargin=0, topMargin=0, bottomMargin=0,
        title="Currículum Vitae - Leidy Diana Principe Quispe",
        author="Leidy Diana Principe Quispe",
        subject="Desarrollo de software, soporte técnico y QA",
        keywords="Leidy Diana Principe Quispe, CV, PHP, Laravel, QA, soporte, Trujillo",
        creator="build_cv_pdf.py")

    side_w = SIDEBAR_W - 2 * SIDE_PAD
    main_x = SIDEBAR_W + MAIN_PAD
    main_w = PAGE_W - main_x - MAIN_PAD
    top = 12 * mm
    sidebar = Frame(SIDE_PAD, FOOTER_H, side_w, PAGE_H - FOOTER_H - 13 * mm,
                    leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="side")
    main = Frame(main_x, FOOTER_H + 2, main_w, PAGE_H - FOOTER_H - top - 2,
                 leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="main")
    full_w = PAGE_W - 2 * MAIN_PAD
    later = Frame(MAIN_PAD, FOOTER_H + 4, full_w, PAGE_H - FOOTER_H - 4 - 17 * mm - 10 * mm,
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="later")
    doc.addPageTemplates([
        PageTemplate(id="first", frames=[sidebar, main], onPage=first_page),
        PageTemplate(id="later", frames=[later], onPage=later_pages),
    ])

    story = sidebar_story(side_w) + [FrameBreak(), NextPageTemplate("later")] + main_story(main_w)
    story += [CondPageBreak(PAGE_H)] + page_two(full_w)
    doc.build(story)
    print(OUT)


if __name__ == "__main__":
    build()
