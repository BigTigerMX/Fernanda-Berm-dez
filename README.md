# Fernanda Ramos · sitio y currículum

Todo sale de su CV (`fuente/cv.pdf`, hecho en Canva). No se añadió ni un dato, cifra ni logro.

## Qué hay
- `sitio/`: la página (HTML, CSS y JS sin dependencias). Español con cambio a inglés.
- `sitio/cv/`: currículum en PDF y Word, español e inglés.
- `sitio-fernanda-ramos-un-archivo.html`: la página entera en un solo archivo, con los CV dentro.

## Cómo se rehace
1. `python3 hacer_fuentes.py`: tipografías (Newsreader, Instrument Sans, Geist Mono; licencia OFL).
2. `python3 glifos.py`: los trazos de la F y la R del monograma.
3. `python3 hacer_cv.py`: los PDF, con su revisión de lector automático (ATS).
4. `python3 hacer_docx.py`: los Word.
5. `python3 armar.py --unico`: la página y su versión de un archivo.
El texto del CV vive en `contenido.py`; la página lo toma de ahí.

## Pendiente de Fernanda (nada de esto se inventó)
- Autorizar que salga en buscadores: hoy lleva `noindex`.
- Colores: el 28 nov pidió «explorar algo azul marino». Quedó en azul marino con el mismo latón y marfil;
  el verde esmeralda está en el historial de git (commit ab3990f) si prefiere regresar.

## Resuelto con su CV del 28 nov (CV_Fernanda_Ramos_Asuntos_Regulatorios_3.pdf)
- «6 años» de experiencia (antes decía 4).
- Diplomado en Regulación Sanitaria para la Industria Farmacéutica: terminado en marzo de 2026.
- Especialidad en Regulación Sanitaria de Medicamentos y Vacunas, UNISA, ene 2026 – ene 2027 (en curso).
- Mino Labs termina en jun 2024: ya no se cruza con Freyr.
- LinkedIn y ciudad: ya vienen en su CV, van en la página y en los currículums.
- Perfil, competencias y logros de cada puesto: tal como los redactó en su CV nuevo.
- Foto: la de estudio que mandó (aretes de perla), recortada al arco de la portada (684×940, el doble de lo que se ve).
