# Portafolio de Eliecer Valerio

Mi sitio personal: un hilo azul recorre la página de principio a fin y pasa por barro, vidrio y metal en 3D. Está en 12 idiomas.

## Verlo

```sh
python3 -m http.server 8000
```

Abre http://localhost:8000. No hay que instalar nada más que Python.

## Estructura

- `index.html` y una carpeta por idioma: el sitio listo para publicar.
- `medios/`: fotos, videos y piezas.
- `fuente/`: lo que se edita. `src.html` es la página, `idiomas/` los textos y `404src.html` la página de error. `python3 fuente/generar.py` genera todo el sitio.

## Créditos

- Fotos (CC0): [Paul Van Cotthem](https://commons.wikimedia.org/wiki/File:Eroded_sandstone_in_the_Antelope_Canyon_%28Unsplash%29.jpg), [Jared Sluyter](https://commons.wikimedia.org/wiki/File:Making_pottery_%28Unsplash%29.jpg) y [Raechel Romero](https://commons.wikimedia.org/wiki/File:Dune_footprints_at_Great_Sand_Dunes_National_Park.jpg).
- Video de muestra: [Coverr](https://coverr.co).
- Tipografía: [Inter](https://github.com/rsms/inter), licencia OFL (`fuente/OFL-Inter.txt`).

© 2026 Eliecer Valerio. Todos los derechos reservados, salvo el material de terceros indicado arriba.
