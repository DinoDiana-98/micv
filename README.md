# Portafolio de Leidy Diana Principe Quispe

Sitio estático de Cinapri. El contenido principal está en HTML y se puede leer sin JavaScript. El botón ES/EN utiliza JavaScript para cambiar de idioma.

## Abrirlo en tu equipo

Necesitas Node.js instalado. No hay dependencias que instalar.

```powershell
npm run dev
```

Abre [http://127.0.0.1:8000](http://127.0.0.1:8000) en el navegador. Para detener el servidor, presiona Ctrl+C en la terminal.

- `index.html`: contenido y enlaces.
- `style.css`: diseño y adaptación a móvil.
- `script.js`: cambio de idioma, logos de tecnologías, sección activa del menú y año del pie de página.
- `img1.jpeg`: retrato.

## Iconos de tecnologías

Los SVG locales de `assets/tech` provienen de [Devicon](https://devicon.dev/) y de los kits o repositorios oficiales de cada herramienta (Docker, Laravel Reverb y Git). El logo de Git fue creado por Jason Long y se usa bajo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Para herramientas sin icono propio, como Active Directory y Wazuh, se usan iniciales. La procedencia de cada icono está en [assets/tech/SOURCES.md](assets/tech/SOURCES.md).

## CV en PDF

El CV descargable está en `output/pdf/CV_Leidy_Diana_Principe_Quispe.pdf` y la web lo enlaza con el botón «Descargar CV». Tiene un diseño sobrio de una página: texto en negro y gris con un único acento azul marino. Para regenerarlo después de cambiar datos en `build_cv_pdf.py` necesitas Python y ReportLab:

```powershell
pip install reportlab
python build_cv_pdf.py
```

Para generar la versión enfocada en desarrollo .NET (pensada para Tgestiona, con desarrollo primero y la experiencia anterior en esa empresa visible), pasa `tgestiona` y, si quieres, la ruta de salida:

```powershell
python build_cv_pdf.py tgestiona
```

La fuente Inter (licencia SIL OFL, ver `assets/fonts/Inter-LICENSE.txt`) se incluye en `assets/fonts`, así que el PDF se ve igual en cualquier sistema.

## Experiencias ocultas

La web y el PDF muestran la trayectoria desde el monitoreo de fraude en TIS (2020). Las experiencias anteriores (Tgestiona y Teleatento) siguen guardadas:

- En `index.html`, dentro de un comentario al final de la lista de experiencia.
- En `build_cv_pdf.py`, marcadas con `True` en la lista `EXPERIENCIA`. Cambia ese valor a `False` para volver a mostrarlas.

## Diseño de la web

Diseño ágil, pensado primero para móvil: modo oscuro con paleta noche (`#07090f`), verde lima (`#c6f432`) y violeta (`#8b7cff`), sin animaciones pesadas. Secciones:

- **Portada**: retrato, nombre, enfoque profesional, botones para descargar el CV o contactar y tres datos rápidos.
- **Experiencia**: línea de tiempo vertical, del puesto actual al más antiguo, y formación.
- **Proyectos**: monitoreo de seguridad con Wazuh y Active Directory, José, NISSI y otros trabajos.
- **Habilidades**: tecnologías agrupadas por área.
- **Contacto**: correo, WhatsApp, LinkedIn y GitHub.

Fuentes: Space Grotesk e Inter (licencia SIL OFL, en `assets/fonts/web`). La preferencia del sistema de reducir movimiento desactiva el pulso del indicador de estado.
