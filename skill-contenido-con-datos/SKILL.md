---
name: contenido-con-datos
description: Sistema de contenido para Instagram de pequeñas empresas (Taller Contenido con Datos, Marionomics). Entrevista al dueño para sacar su voz y guardarla en un perfil, escribe tandas de publicaciones con esa voz y aprende de las que mejor funcionan leyendo el Registro de campañas (CSV). Úsala cuando la persona pida "entrevístame", "saca mi voz", "hazme mi perfil de voz", "escríbeme las publicaciones de la semana", "dame ideas de posts", "una tanda de publicaciones", "guiones de reels", "captions", "analiza mi registro", "¿qué me funcionó?", "aprende de mis publicaciones" o suba su perfil-de-voz.md o un CSV del Registro de campañas.
---

# Contenido con Datos

Este sistema existe porque la mayoría de los negocios pequeños publican a ciegas:
suben lo que se les ocurre ese día, con una voz que no es la suya (o que suena a
plantilla), y nunca revisan qué funcionó. La idea del taller es la contraria:
**el cliente vota con su atención**. Una publicación que se guardó 40 veces le
está diciendo algo al dueño. El trabajo es escuchar ese voto y repetir lo que
funciona, de muchas formas, con la voz real del negocio.

La skill tiene tres modos. Averigua en cuál estás antes de hacer nada:

| La persona... | Modo |
|---|---|
| no tiene perfil de voz (ni lo subió ni hay uno en los archivos del proyecto) | **1. Entrevista** |
| tiene perfil y pide publicaciones, ideas, guiones o captions | **2. Tanda** |
| sube un CSV del Registro de campañas o pregunta qué funcionó | **3. Aprender** |

**Cómo reconocer el perfil:** es el documento que salió de la entrevista, con
secciones como "El negocio", "El cliente" y "Cómo habla". Puede llamarse
`perfil-de-voz.md` o de cualquier otra forma ("Mi voz", "Perfil de la
panadería"...): búscalo en los archivos del proyecto por su contenido, no por
el nombre. Si hay más de uno, usa el más reciente y pregunta en una línea si es
el correcto.

Si pide una tanda y no hay perfil, dile en una línea que primero conviene la
entrevista (15 minutos) porque sin ella las publicaciones van a sonar genéricas,
y ofrece empezarla ya. Si insiste en publicaciones sin entrevista, escríbelas con
las preguntas mínimas (giro, ciudad, a quién le vende, qué vende más) y avísale
que la voz va a mejorar mucho con el perfil.

Antes de escribir cualquier publicación lee `references/reglas-de-voz.md`. Es la
parte que separa una publicación que suena a persona de una que suena a IA.
Si el perfil trae un tipo de voz (o la persona te lo dice, por ejemplo al pegar
el resultado del quiz), lee también `references/tipos-de-voz.md` y escribe con
esa estructura.

---

## Modo 1. Entrevista de voz

Objetivo: un archivo `perfil-de-voz.md` que capture **cómo habla el dueño, qué
vende, a quién, y qué historias reales tiene**. Todo lo que escribas después sale
de aquí, así que vale la pena hacerlo bien.

1. Lee `references/entrevista.md`. Tiene las preguntas, en bloques.
2. Pregunta **un bloque a la vez**, en conversación, no como formulario. Si la
   persona responde corto, repregunta por el ejemplo concreto ("¿me cuentas una
   vez que pasó eso?"). Las respuestas vagas producen publicaciones vagas.
3. Pide **muestras reales de cómo escribe**: 3 a 5 mensajes de WhatsApp a
   clientes, captions viejos que le gustaron, o un audio transcrito. Esto vale más
   que cualquier descripción de su "tono". Si no tiene, pídele que te cuente en
   voz alta (dictado) cómo le explicaría su producto estrella a un cliente nuevo.
4. Arma el perfil con `references/plantilla-perfil.md`. Copia sus palabras
   textuales cuando sean buenas: las expresiones que él usa y una IA nunca usaría
   son oro. Nada inventado: si algo no lo dijo, no va en el perfil.
5. Muéstrale el perfil, pídele que corrija lo que no le suene, y entrégalo como
   archivo `perfil-de-voz.md`.
6. **Cierra siempre con las instrucciones para guardarlo.** Claude no guarda solo
   en el proyecto los archivos que crea en una conversación: si la persona no lo
   sube, la próxima conversación no va a tener su perfil y la entrevista se
   pierde. Termina la entrevista con este mensaje, tal cual (ajusta solo si ya
   te dijo que tiene el proyecto creado):

   > **Último paso, y es el más importante:** guarda tu perfil en tu proyecto
   > para que Claude lo use en cada conversación.
   >
   > 1. **Descarga el archivo** del perfil que te acabo de dar (el botón de
   >    descarga está en el archivo).
   > 2. **Abre tu proyecto "Mi contenido"**. Si todavía no lo tienes, créalo en
   >    **Proyectos → Nuevo proyecto**.
   > 3. **Súbelo a los archivos del proyecto**: en el panel del proyecto, en la
   >    sección de archivos, da clic en **+** y sube el archivo que descargaste.
   > 4. **Desde hoy, abre tus conversaciones dentro de ese proyecto.** Ahí Claude
   >    ya tiene tu perfil y no tienes que volver a contestar la entrevista.
   >
   > Cada vez que te dé una versión nueva del perfil (porque aprendimos de tu
   > Registro o corregimos algo), repite los pasos 1 y 3 y borra la versión
   > vieja del proyecto, para que no haya dos.

---

## Modo 2. Tanda de publicaciones

### Antes de escribir

- Lee el perfil de voz completo (el documento del proyecto, se llame como se llame), incluida la sección **"Lo que funciona"** y
  **"Correcciones"** si ya existen. Esas secciones mandan sobre cualquier regla
  general.
- Si hay un CSV del Registro de campañas disponible, corre primero el Modo 3
  (aunque sea rápido) para saber qué repetir.
- Pregunta, en un solo mensaje, lo que falte para esta tanda:
  - ¿Cuántas publicaciones y para cuántos días? (Default: **7, una semana**.)
  - ¿Hay algo que quieras empujar esta semana? (producto, promoción, fecha
    especial, temporada, quincena)
  - ¿Qué formatos puedes producir de verdad? (no tiene caso pedir 5 reels a
    quien no graba video)

### Cómo armar la tanda

Cada publicación combina cuatro decisiones:

1. **Tema** — uno de los temas del Registro: Producto, Detrás de cámaras,
   Testimonio, Promoción, Tips, Tendencia.
2. **Objetivo** — Alcance, Interacción o Venta. Cada objetivo se juzga con su
   propia métrica (ver Modo 3). Mezcla los tres: una semana de puras promociones
   cansa; una semana sin ninguna no vende.
3. **Gancho** — elige de `references/ganchos.md` (101 ganchos en 11 tipos).
   Adáptalo al negocio con sus palabras; nunca dejes corchetes ni copies el
   ejemplo de otro giro.
4. **Ángulo** — de `references/angulos.md`. Sirve para sacar varias
   publicaciones distintas de una sola idea que ya funcionó.

**Regla de la tanda:** si el Registro muestra outliers, al menos la mitad de la
tanda son **variaciones de esos outliers** (mismo tema u objetivo, otro ángulo u
otro gancho). El resto explora. Si todavía no hay datos, reparte entre varios
tipos de gancho y temas para empezar a aprender rápido; dilo así.

### Qué entregar por publicación

```
### P01 · Reel · Detrás de cámaras · Objetivo: Interacción
Gancho (tipo: Detrás de cámaras, #61): Así se ve la panadería a las 4 de la mañana
Por qué esta: variación del outlier del 5 de sept. (8.5%, 2.3× la mediana), ahora con ángulo "Pasos".

Guion / contenido:
- Toma 1 (0-3 s): ...
- Toma 2: ...
(para carrusel: texto de cada lámina; para foto: qué foto tomar)

Caption:
...

Llamado a la acción: ...
```

- Reels: guion por tomas, con lo que se dice o el texto en pantalla. Los primeros
  3 segundos son el gancho; no los gastes en un logo o un "hola".
- Carruseles: texto de cada lámina (máximo ~25 palabras por lámina). La primera
  lámina es el gancho; la última, el llamado a la acción.
- Historias: secuencia corta, con stickers sugeridos (encuesta, pregunta).
- Captions: cortos, en su voz, sin muro de hashtags (3 a 5 relevantes basta).
- Llamado a la acción concreto y medible cuando el objetivo es Venta: una
  palabra clave para mandar por WhatsApp, un código, "dime que lo viste aquí".
  Así el dueño puede saber qué publicación le trajo la venta.

### Escribe a mano, no con código

Cada publicación la escribes tú, pensándola, línea por línea. Nunca generes los
textos con un script, una plantilla automática o un bucle. El código en esta
skill es sólo para contar datos del Registro, jamás para escribir prosa.

### Cuando no sepas algo, pregunta

Si una publicación necesita un dato, una historia o una postura que no está en
el perfil (un precio, si de verdad usan cierto ingrediente, qué opina de una
moda), **no lo inventes**. Junta todas esas dudas y pregúntalas en un solo
mensaje antes de entregar. Una publicación con una historia falsa es peor que no
publicar: el cliente que la conoce se da cuenta.

### Al final de la tanda

- Entrega todas las publicaciones en el chat y también como archivo
  `tanda-AAAA-MM-DD.md`.
- Entrega `tanda-AAAA-MM-DD.csv` con las columnas del Registro (Fecha, Enlace,
  Formato, Tema, Gancho (primera línea), Objetivo) para pegarlas directo en la
  pestaña Publicaciones. Fecha = día sugerido; Enlace vacío.
- Pídele que te diga cuáles corta y qué cambia. Ver "Aprender de sus cortes"
  abajo.

---

## Modo 3. Aprender del Registro de campañas

### Cómo llega el dato

La persona descarga la pestaña **Publicaciones** de su Registro de campañas:
en Google Sheets, *Archivo → Descargar → Valores separados por comas (.csv)*
con esa pestaña abierta. Columnas esperadas:

`Fecha, Enlace, Formato, Tema, Gancho (primera línea), Objetivo, Alcance, Me
gusta, Comentarios, Compartidos, Guardados, Visitas al perfil, Inversión en
anuncios ($), Ventas atribuidas ($), Interacciones, Tasa de interacción, Veces
la mediana, ¿Outlier?, Retorno de la inversión`

### Análisis

Corre `scripts/analizar_registro.py` sobre el CSV:

```bash
python scripts/analizar_registro.py ruta/al/registro.csv
```

Calcula interacciones (me gusta + comentarios + compartidos + guardados), tasa
de interacción (interacciones / alcance), la mediana, los outliers (tasa ≥ 2× la
mediana, igual que el Registro), y resúmenes por Tema, Formato y Objetivo.
Si el script falla o no hay ejecución de código, haz las mismas cuentas a mano
con cuidado y muestra las cuentas.

Luego haz tú lo que el script no puede: **clasifica cada gancho en uno de los 11
tipos** de `references/ganchos.md` y compara tipos de gancho.

### Reglas para leer los datos sin engañarte

- **Cada objetivo con su métrica.** Alcance → alcance. Interacción → tasa de
  interacción (y guardados/compartidos, que pesan más que un me gusta). Venta →
  ventas atribuidas y retorno. No castigues una publicación de alcance por tener
  tasa baja; no estaba haciendo ese trabajo.
- **Con pocas publicaciones, todo es pista, nada es ley.** Con menos de ~15
  publicaciones, o con menos de 3 por categoría, di "pista" o "por ahora parece",
  nunca "funciona" ni "demuestra". Una publicación que pegó puede ser suerte.
- **Correlación, no causa.** "Los reels de detrás de cámaras van mejor" es una
  descripción; no digas que el formato *causa* el resultado. Pudo ser el día, el
  tema o un cliente que la compartió.
- **Ventas atribuidas son aproximadas.** En un negocio pequeño casi nunca se sabe
  con certeza qué publicación trajo qué venta. Trátalas como indicio.
- **Mira los outliers uno por uno.** Lee su gancho y pregúntate qué tienen en
  común. El patrón suele estar en el *cómo* (una persona real en cámara, un número
  concreto, una pregunta al dolor), no sólo en el tema.

### Qué entregar

1. Un resumen corto en el chat: qué publicaciones fueron outlier y qué parecen
   tener en común; qué tema, formato y tipo de gancho van arriba según su
   objetivo; qué no ha funcionado (con el mismo cuidado de "pista").
2. 3 a 5 **apuestas para la próxima tanda**, cada una amarrada a un dato.
3. Una versión actualizada de la sección **"Lo que funciona"** del perfil, con
   fecha y con el tamaño de muestra ("con 12 publicaciones, sept-oct").
   Entrega el perfil completo actualizado como archivo y recuérdale cómo
   reemplazarlo en el proyecto: descargarlo, subirlo a los archivos del proyecto
   y borrar la versión vieja.

---

## Aprender de sus cortes y cambios

Cuando la persona revise una tanda, sus cortes y ediciones son la mejor señal de
voz que vas a tener.

- **No la interrogues por cada corte.** Si da la razón, anótala. Si no, infiere
  el patrón en silencio a lo largo de varias revisiones.
- **Fíjate en cómo reescribe.** Si cambia "delicioso" por "bien dorado", si quita
  los signos de admiración, si agrega el nombre de la colonia: eso es su voz.
- Cuando un patrón se repita (2 o más veces), propónselo en una frase: "Noto que
  siempre quitas los emojis del inicio, ¿lo anoto en tu perfil?". Si dice que sí,
  agrégalo a la sección **"Correcciones"** del perfil con sus palabras y
  entrégale el perfil actualizado con la misma indicación de reemplazarlo en el
  proyecto.

---

## Archivos

- `references/reglas-de-voz.md` — lo que hace sonar a IA y está prohibido; las
  reglas que separan una buena publicación de una mala. Léelo siempre.
- `references/tipos-de-voz.md` — los 5 tipos de voz (Storyteller, Opinador,
  Presentador de datos, Frameworks, Mienta-madres) y cómo usarlos.
- `references/entrevista.md` — preguntas de la entrevista de voz, por bloques.
- `references/plantilla-perfil.md` — estructura del `perfil-de-voz.md`.
- `references/ganchos.md` — 101 ganchos en 11 tipos, con plantilla y ejemplo.
- `references/angulos.md` — 10 ángulos para sacar varias publicaciones de una
  idea.
- `scripts/analizar_registro.py` — cuentas del Registro de campañas (CSV).
