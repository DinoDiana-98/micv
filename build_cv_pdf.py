"""Genera el CV en PDF (diseño sobrio) de Leidy Diana Principe Quispe.

Uso:  python build_cv_pdf.py
Requiere: reportlab (pip install reportlab)

Las fuentes Inter (licencia OFL) están en assets/fonts, así que el resultado
es el mismo en cualquier sistema.

Las experiencias anteriores a 2020 están ocultas (último valor True en
EXPERIENCIA). Para volver a mostrarlas, cambia ese valor a False.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)
from reportlab.platypus.flowables import HRFlowable

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output" / "pdf" / "CV_Leidy_Diana_Principe_Quispe.pdf"
PHOTO = ROOT / "img1.jpeg"
FONTS = ROOT / "assets" / "fonts"
W, H = A4
MX, MY = 36, 30  # márgenes
CW = W - 2 * MX - 12  # ancho útil (el marco de reportlab añade 6 pt por lado)

# Paleta sobria: texto casi negro, grises y un único acento azul marino
INK = colors.HexColor("#1C1F24")
BODY = colors.HexColor("#33373D")
MUTED = colors.HexColor("#6B7078")
RULE = colors.HexColor("#D5D8DC")
ACCENT = colors.HexColor("#1F3A5F")

EMAIL = "dprincipe.q@gmail.com"
PHONE = "+51 904 908 206"
LINKEDIN = "https://www.linkedin.com/in/leidy-diana-principe-quispe-8ba739131/"
GITHUB = "https://github.com/DinoDiana-98"
WEB = "https://dinodiana-98.github.io/micv/"

for name, file in {
    "Inter": "Inter-Regular.ttf", "Inter-Medium": "Inter-Medium.ttf",
    "Inter-SemiBold": "Inter-SemiBold.ttf", "Inter-Bold": "Inter-Bold.ttf",
    "Inter-Italic": "Inter-Italic.ttf",
}.items():
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-SemiBold",
                              italic="Inter-Italic", boldItalic="Inter-SemiBold")


def S(**kw):
    base = {"name": "s", "fontName": "Inter", "fontSize": 8.7, "leading": 11.9, "textColor": BODY}
    base.update(kw)
    return ParagraphStyle(**base)


NAME = S(fontName="Inter-Bold", fontSize=20, leading=24, textColor=INK)
TITLE = S(fontName="Inter-Medium", fontSize=10.5, leading=14, textColor=ACCENT)
CONTACT = S(fontSize=8.3, leading=11.6, textColor=MUTED)
SECTION = S(fontName="Inter-Bold", fontSize=9, leading=12, textColor=ACCENT)
ROLE = S(fontName="Inter-SemiBold", fontSize=9.3, leading=12, textColor=INK)
COMPANY = S(fontSize=8.5, leading=11.2, textColor=MUTED)
DATE = S(fontSize=8.3, leading=12, textColor=MUTED, alignment=TA_RIGHT)
BULLET = S(leftIndent=10, bulletIndent=1, spaceAfter=.8)
SKILL = S(fontSize=8.7, leading=11.9)


def link(url, label):
    return f'<link href="{url}" color="#33373D">{label}</link>'


# ---------------------------------------------------------------- contenido
PERFIL = (
    "Profesional de TI con experiencia en <b>administración de sistemas, seguridad y desarrollo</b>. "
    "Administro Active Directory y servidores Ubuntu, implementé Wazuh y automaticé alertas de seguridad "
    "a Slack. Desarrollo en Java con Apache Tomcat, C# y .NET 8, y PHP con Laravel sobre SQL Server, y "
    "automatizo pruebas con Python y Playwright. Mi etapa en monitoreo de fraude me dio criterio para "
    "detectar lo anómalo y escalarlo a tiempo."
)

# (fechas, cargo, empresa, viñetas, oculta)
EXPERIENCIA = [
    ("Oct 2026 – Actualidad", "Asistente de Archivo · funciones de sistemas y soporte", "Gerencia SAC · Trujillo", [
        "Administro Active Directory: altas y bajas de usuarios, políticas de grupo y accesos.",
        "Implementé Wazuh para el monitoreo de seguridad y automaticé alertas del Active Directory a Slack, "
        "en reemplazo de la revisión manual de registros.",
        "Programo en Java sobre Apache Tomcat y administro el servidor Ubuntu donde corre la aplicación "
        "(reinicios y arranque del servicio).",
        "Implemento la asistencia por biometría y un proceso automático de notificaciones de WhatsApp, y "
        "brindo soporte a usuarios.",
    ], False),
    ("Mar – Sep 2026", "Programadora y analista de soporte", "SOLTECJS", [
        "Desarrollé aplicaciones de escritorio en C# y .NET 8 (Windows Forms y WebView2).",
        "Desarrollé sistemas web con PHP y Laravel sobre SQL Server.",
        "Soporte a usuarios, automatización con Python y Playwright y pruebas de facturación electrónica.",
    ], False),
    ("Nov 2023 – Ene 2025", "Desarrolladora de software y soporte tecnológico", "Rolex Constructores SAC", [
        "Implementé soluciones y brindé soporte tecnológico.",
        "Desarrollé una aplicación móvil con geolocalización para el control de asistencia.",
    ], False),
    ("Jul – Oct 2023", "Diseñadora BIM", "Arqkon", [
        "Diseñé planos para colegios del Bicentenario siguiendo estándares BIM internacionales.",
    ], False),
    ("Jun 2022 – Feb 2023", "Prácticas preprofesionales de desarrollo web",
     "Universidad Nacional de Trujillo · Facultad de Enfermería", [
        "Desarrollé el sitio web institucional, señalado como contribución para la acreditación SINEACE.",
    ], False),
    ("Feb 2020 – Feb 2021", "Técnico en monitoreo de fraude", "Telefónica Ingeniería de Seguridad · TIS", [
        "Verifiqué solicitudes y ventas, detecté errores e indicios de fraude y reporté hallazgos en la "
        "Jefatura de Prevención.",
    ], False),
    # --- Experiencias anteriores, ocultas por ahora ---
    ("Sep 2019 – Feb 2020", "Digitadora", "Tgestiona · Movistar Te Ayuda", [
        "Operé aplicaciones de servicios móviles y fijos (Atis, CMS y Gestel) y escalé incidencias masivas.",
    ], True),
    ("Dic 2016 – Sep 2017", "Asesora de ventas y back office", "Teleatento · Movistar", [
        "Promoví planes móviles por teléfono en Televentas Argentina con +Simple, Remedy y Equifax; "
        "luego apoyé el back office de Movistar fija.",
    ], True),
]

PROYECTOS = [
    ("José", "en desarrollo",
     "Sistema de centro de atención: solicitudes y tickets con trazabilidad, chat y actualizaciones en tiempo "
     "real. PHP, Laravel, Reverb, MariaDB, Docker y PHPUnit."),
    ("NISSI", "en desarrollo",
     "Producto propio de gestión de servicios, citas y disponibilidad. PHP, Laravel, Tailwind CSS y MariaDB."),
    ("Pipeline DevSecOps", link("https://github.com/DinoDiana-98/devsecops-security-pipeline", "repositorio"),
     "Práctica de seguridad en CI/CD con GitHub Actions, Gitleaks, Bandit y Trivy."),
    ("Laboratorio OWASP Top 10", "práctica", "Análisis de vulnerabilidades y reporte técnico."),
    ("CINAPRI EDU", link("https://www.tiktok.com/@cinapri.pq", "canal"),
     "Contenido educativo sobre prevención de estafas y ciberhigiene."),
]

HABILIDADES = [
    ("Seguridad y servidores", "Wazuh, Active Directory, Windows Server, Ubuntu Server, Apache Tomcat, "
                               "alertas con Slack"),
    ("Desarrollo", "Java, C#, .NET 8, Windows Forms, WebView2, PHP, Laravel, JavaScript, Tailwind CSS, Vite"),
    ("Bases de datos", "SQL Server, MariaDB, MySQL, SQLite"),
    ("QA y DevOps", "Python, Playwright, PHPUnit, Docker, Docker Compose, GitHub Actions, Git"),
]


# ---------------------------------------------------------------- bloques
def section(title):
    return [Spacer(1, 8), Paragraph(title.upper(), SECTION), Spacer(1, 2),
            HRFlowable(width="100%", thickness=.6, color=RULE, spaceBefore=0, spaceAfter=5)]


def header():
    contacto = " · ".join(["Trujillo, Perú", PHONE, link(f"mailto:{EMAIL}", EMAIL)])
    enlaces = " · ".join([link(LINKEDIN, "LinkedIn"), link(GITHUB, "GitHub"),
                          link(WEB, "dinodiana-98.github.io/micv")])
    left = [Paragraph("Leidy Diana Principe Quispe", NAME), Spacer(1, 2),
            Paragraph("Sistemas y seguridad · Soporte TI · Desarrollo", TITLE), Spacer(1, 6),
            Paragraph(contacto, CONTACT), Paragraph(enlaces, CONTACT)]
    size = 66
    t = Table([[left, Image(str(PHOTO), size, size)]], colWidths=[CW - size - 6, size + 6])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [t, Spacer(1, 7), HRFlowable(width="100%", thickness=1.2, color=ACCENT, spaceAfter=0)]


def job(fechas, cargo, empresa, vinetas):
    head = Table([[[Paragraph(cargo, ROLE), Paragraph(empresa, COMPANY)], Paragraph(fechas, DATE)]],
                 colWidths=[CW - 112, 112])
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                              ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                              ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    body = [Paragraph(v, BULLET, bulletText="•") for v in vinetas]
    return KeepTogether([head] + body + [Spacer(1, 5)])


def skills_table():
    rows = [[Paragraph(f"<b>{k}</b>", SKILL), Paragraph(v, SKILL)] for k, v in HABILIDADES]
    t = Table(rows, colWidths=[128, CW - 128])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    return t


def footer(c, doc):
    c.saveState()
    c.setFont("Inter", 7.6)
    c.setFillColor(MUTED)
    c.drawString(MX + 6, 18, "Leidy Diana Principe Quispe · Currículum vitae")
    c.drawRightString(W - MX - 6, 18, f"{doc.page}")
    c.restoreState()


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=MX, rightMargin=MX, topMargin=MY, bottomMargin=MY,
                            title="Currículum Vitae - Leidy Diana Principe Quispe",
                            author="Leidy Diana Principe Quispe",
                            subject="Sistemas y seguridad, soporte TI y desarrollo",
                            keywords="Leidy Diana Principe Quispe, CV, Wazuh, Active Directory, Ubuntu, Java, "
                                     "C#, .NET, Laravel, soporte TI, Trujillo",
                            creator="build_cv_pdf.py")
    story = header()
    story += section("Perfil") + [Paragraph(PERFIL, S())]
    story += section("Experiencia")
    story += [job(f, c, e, v) for f, c, e, v, oculta in EXPERIENCIA if not oculta]
    story += section("Habilidades técnicas") + [skills_table()]
    story += section("Proyectos y práctica")
    story += [Paragraph(f"<b>{t}</b> <font color='#6B7078'>({estado})</font>: {d}", BULLET, bulletText="•")
              for t, estado, d in PROYECTOS]
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(OUT)


if __name__ == "__main__":
    build()
