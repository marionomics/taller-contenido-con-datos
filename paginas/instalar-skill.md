[← Volver a la página del taller](../README.md)

# Cómo instalar una skill en Claude

**Por qué importa:** una skill es un paquete de instrucciones que Claude usa por su cuenta cuando hace falta. La instalas una vez y ya no tienes que explicarle todo en cada conversación. El sistema de IA del taller (`contenido-con-datos`) es una skill: así es como Claude sabe entrevistarte, escribir con tu voz y leer tu Registro.

Funciona con la cuenta gratis de Claude. Hazlo desde la computadora, en [claude.ai](https://claude.ai); después también la puedes usar en el celular. Te toma unos 10 minutos.

> Las imágenes son ilustraciones: Claude cambia los nombres de sus menús de vez en cuando. Si algo no aparece igual, busca la palabra clave ("Capacidades", "Skills") dentro de Configuración.

---

## 1. Descarga la skill y NO la descomprimas

Descarga **[contenido-con-datos.zip](https://github.com/marionomics/taller-contenido-con-datos/raw/main/descargas/contenido-con-datos.zip)**. Déjalo tal cual en tu carpeta de Descargas: Claude necesita el archivo .zip completo, no la carpeta.

> En Mac, Safari a veces descomprime los .zip solo. Si en Descargas ves una carpeta en lugar del .zip, descárgalo desde Chrome, o da clic derecho en la carpeta → **Comprimir**.

## 2. Enciende "Crear y editar archivos"

Entra a **Configuración → Capacidades** y enciende **Crear y editar archivos** (en algunas cuentas aparece como **Ejecución de código y creación de archivos**). Las skills no funcionan sin esto.

![Configuración, sección Capacidades, con el interruptor Crear y editar archivos encendido](../img/sk-1-capacidades.jpg)

## 3. Abre Personalizar → Skills y da clic en "+"

En el menú de tu cuenta entra a **Personalizar → Skills**. Vas a ver las skills que ya trae Claude. Arriba a la derecha está el botón **+**.

![Página Skills con el botón + resaltado arriba a la derecha](../img/sk-2-skills.jpg)

## 4. Elige "Crear skill" → "Subir una skill"

En el menú que se abre, elige **Crear skill** y luego **Subir una skill** (en inglés: *Create skill → Upload a skill*).

![Menú del botón + con las opciones Crear skill y Subir una skill resaltadas](../img/sk-3-subir.jpg)

## 5. Sube el .zip

Arrastra `contenido-con-datos.zip` a la ventana, o da clic para buscarlo en Descargas, y confirma.

![Ventana Subir una skill con el archivo contenido-con-datos.zip listo para subir](../img/sk-4-zip.jpg)

## 6. Revisa que esté encendida

La skill aparece en tu lista como **contenido-con-datos**, con el interruptor encendido. Solo tú la ves.

![Lista de skills con contenido-con-datos encendida hasta arriba](../img/sk-5-lista.jpg)

## 7. Pruébala dentro de tu proyecto

Crea un proyecto llamado **"Mi contenido"** (**Proyectos → Nuevo proyecto**). Abre una conversación dentro y escribe:

**"Entrevístame para sacar mi perfil de voz"**

Si hiciste el [quiz de tipos de voz](https://claude.ai/artifact/CwytgSPMLbwdm47r8yVRwc), pega primero el texto que te dio al final.

![Proyecto Mi contenido con el mensaje Entrevístame para sacar mi perfil de voz escrito en el chat](../img/sk-6-probar.jpg)

## 8. Guarda tu perfil en el proyecto (no te lo saltes)

**Por qué importa:** la entrevista es larga y todo lo que escribe el sistema después sale de ahí. Pero Claude no guarda solo en el proyecto los archivos que crea en una conversación. Si no subes tu perfil, la próxima vez Claude no lo va a tener y vas a tener que contestar todo otra vez.

Al terminar la entrevista, Claude te entrega un archivo con tu perfil de voz (el nombre puede variar, no importa). Entonces:

1. **Descárgalo** con el botón de descarga del archivo.
2. En tu proyecto **"Mi contenido"**, busca la sección de **archivos del proyecto** (en el panel del proyecto), da clic en **+** y **sube el archivo** que descargaste.
3. **Abre siempre tus conversaciones dentro de ese proyecto.** Ahí Claude ya conoce tu negocio, tus clientes y tu forma de hablar.

Cuando Claude te dé una versión nueva del perfil (por ejemplo, después de analizar tu Registro), haz lo mismo y borra la versión vieja del proyecto para que no haya dos.

---

## Si algo falla

- **"No encuentro Skills."** Revisa que hayas encendido *Crear y editar archivos* (paso 2) y recarga la página.
- **"Me marca error al subir."** Casi siempre es porque se subió la carpeta descomprimida o un .zip que se volvió a comprimir. Descarga de nuevo el .zip original y súbelo sin abrirlo.
- **"Claude me vuelve a hacer la entrevista."** Tu perfil no está en el proyecto, o abriste la conversación fuera de él. Revisa el paso 8.
- **"Claude no usa la skill."** Revisa que el interruptor esté encendido (paso 6) y pídeselo con las palabras de arriba. También puedes escribir: *"Usa la skill contenido-con-datos"*.
- **Cuenta de trabajo (Team o Enterprise):** si no te aparece la opción de subir, tu organización la desactivó. Usa tu cuenta personal.

---

**Siguiente:** [la guía de instalación y uso en PDF](https://github.com/marionomics/taller-contenido-con-datos/raw/main/descargas/guia-instalacion.pdf), con la rutina de cada semana y cada mes.

[← Volver a la página del taller](../README.md)
