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
- `script.js`: cambio de idioma, año del pie de página, interacción de iconos y animaciones.
- `img1.jpeg`: retrato.

## Iconos de tecnologías

Los SVG locales de `assets/tech` provienen de [Devicon](https://devicon.dev/) y [Simple Icons](https://simpleicons.org/) (Pusher). El símbolo de [Docker](https://www.docker.com/company/newsroom/media-resources/) procede de su kit oficial, el de [Laravel Reverb](https://github.com/laravel/reverb/blob/main/art/logo.svg) de su repositorio oficial y el de [Git](https://git-scm.com/community/logos) del sitio de Git. El logo de Git fue creado por Jason Long y se usa bajo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Los nombres de tecnologías se muestran al pasar el cursor, enfocar o tocar cada icono. Para herramientas sin icono propio se usan iniciales.

La procedencia de cada icono está documentada en [assets/tech/SOURCES.md](assets/tech/SOURCES.md). La portada tiene escritura animada y un fondo sutil. El perfil muestra ondas suaves y las secciones aparecen gradualmente al desplazarse. Contacto escribe el título y el mensaje al entrar en pantalla. La preferencia del sistema de reducir movimiento desactiva estos efectos. En móvil, la navegación muestra la sección activa y el retrato usa un recorte más compacto.

## CV en PDF

El CV descargable está en `output/pdf/CV_Leidy_Diana_Principe_Quispe.pdf` y el portafolio lo enlaza con el botón «Descargar CV». Para regenerarlo después de cambiar datos en `build_cv_pdf.py` necesitas Python y ReportLab:

```powershell
pip install reportlab
python build_cv_pdf.py
```

La fuente Inter (licencia SIL OFL, ver `assets/fonts/Inter-LICENSE.txt`) se incluye en `assets/fonts`, así que el PDF se ve igual en cualquier sistema.

Los logos del PDF están en `assets/tech/png`: son copias en PNG de los SVG de `assets/tech` (mismas fuentes y licencias).

## Diseño de la web

Modo oscuro con paleta noche (`#07090f`), verde lima (`#c6f432`) para tecnología y calidad, violeta (`#8b7cff`) para clientes y operación, y cian (`#3de0d0`) como acento. Secciones:

- **Portada**: nombre en tipografía gigante con animación por letras, palabra rotativa, retrato con inclinación 3D al mover el cursor y fondo de aurora.
- **Cinta de tecnologías** con los logos en movimiento continuo.
- **Sobre mí** en cuadrícula *bento*, con cifras animadas.
- **Trayectoria** con desplazamiento horizontal al hacer scroll (en móvil y con movimiento reducido se muestra en vertical).
- **Proyectos** con vistas ilustrativas de José y NISSI.
- **Contacto** con título gigante y accesos directos.

Fuentes: Space Grotesk, Inter y JetBrains Mono (licencia SIL OFL, en `assets/fonts/web`). La preferencia del sistema de reducir movimiento desactiva las animaciones.
