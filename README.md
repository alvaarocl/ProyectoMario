<h1 align="center">🎮 Proyecto Mario BROS - Factory Edition 📦</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Pyxel-Game_Engine-ff69b4.svg" alt="Pyxel">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</p>

<p align="center">
  <i>Un trepidante juego arcade de gestión de paquetes desarrollado en Python utilizando el motor de gráficos retro Pyxel. Controla a Mario y Luigi en su nuevo y caótico trabajo en la fábrica bajo la estricta mirada del Jefe.</i>
</p>

<hr>

## 📌 Tabla de Contenidos

- [Acerca del Proyecto](#-acerca-del-proyecto)
- [Demostración](#-demostración)
- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación y Ejecución](#-instalación-y-ejecución)
- [Controles](#-controles)
- [Mecánicas del Juego](#-mecánicas-del-juego)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Contacto](#-contacto)

## 🌟 Acerca del Proyecto

**Proyecto Mario BROS - Factory Edition** fue desarrollado como parte de mi etapa formativa y portafolio profesional para demostrar mis habilidades en el diseño de arquitectura de software, Programación Orientada a Objetos (POO) y lógica de videojuegos.

El objetivo del juego es coordinar a Mario y Luigi moviéndolos entre distintos pisos de la fábrica para transferir paquetes por las cintas transportadoras hasta el camión de reparto, evitando a toda costa que los paquetes caigan y el jefe se enfade.

## 🎬 Demostración

> 💡 **Nota:** *Aquí puedes añadir tu GIF o video grabado (por ejemplo, con la extensión Remotion, OBS o ScreenToGif).*

<p align="center">
  <!-- Reemplaza el enlace src con tu GIF/Video. Puedes usar un tag de video: -->
  <!-- <video src="assets/demo.mp4" width="600" controls autoplay loop></video> -->
  <img src="https://via.placeholder.com/600x300.png?text=Inserta+tu+GIF/Video+Aqui" alt="Gameplay Demo">
</p>

## ✨ Características

* **Estética Retro de 8-Bits:** Desarrollado íntegramente con `pyxel`, ofreciendo gráficos limitados por paletas nostálgicas y rendimiento ultra-rápido.
* **Múltiples Dificultades:** 
  * 🟢 **Fácil**
  * 🟡 **Medio**
  * 🔴 **Extremo**
  * 🤪 **CRAZY:** (¡Cuidado, los controles están invertidos!)
* **Gestión de Entidades:** Sistemas modulares manejando personajes, jefe, camión de reparto y objetos.
* **Patrones de Diseño:** Arquitectura escalable separando Interfaz (UI), Entidades y Lógica de Negocio.

## ⚙️ Requisitos

Asegúrate de tener instalado en tu sistema:
* [Python 3.8+](https://www.python.org/downloads/)
* `pip` (Gestor de paquetes de Python)

## 🚀 Instalación y Ejecución

1. **Clonar el repositorio:**
```bash
git clone https://github.com/alvaarocl/ProyectoMario.git
cd ProyectoMario
```

2. **Crear un entorno virtual (opcional pero recomendado):**
```bash
python -m venv venv
# Activar en Windows
venv\Scripts\activate
# Activar en macOS/Linux
source venv/bin/activate
```

3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

4. **Ejecutar el juego:**
```bash
python juego.py
```

## 🎮 Controles

| Personaje / Acción | Tecla / Acción |
| :--- | :--- |
| **Mario (Izquierda)** | `W` (Subir) / `S` (Bajar) |
| **Luigi (Derecha)** | `Flecha Arriba` (Subir) / `Flecha Abajo` (Bajar) |
| **Menú Principal** | Teclas `1`, `2`, `3` o `4` para seleccionar nivel. |
| **Game Over** | `Enter` para salir. |

*(⚠️ En el nivel **CRAZY (4)**, los controles de dirección están invertidos).*

## 🧩 Mecánicas del Juego

1. **Cintas Transportadoras:** Los paquetes se mueven automáticamente. Mario y Luigi deben posicionarse en el piso correcto para pasar el paquete de una cinta a la siguiente.
2. **Entregas al Camión:** Completa la ruta pasando el paquete por todas las cintas hasta que caiga dentro del camión de reparto.
3. **El Jefe:** Cometer errores (dejar caer paquetes) despertará la ira del jefe, lo que puede paralizar el juego o penalizar tu puntuación.
4. **Game Over:** Acumula demasiados fallos y estarás despedido.

## 📁 Estructura del Proyecto

```text
ProyectoMario/
├── assets/                  # Recursos gráficos (assets.pyxres)
├── game/                    # Lógica principal del juego
│   ├── UI/                  # Elementos de interfaz (Marcadores)
│   ├── entidades/           # Clases de objetos (Mario, Jefe, Camión, Paquete)
│   ├── config.py            # Configuraciones de niveles y dificultades
│   └── nivel.py             # Generador dinámico de niveles y cintas
├── juego.py                 # Punto de entrada y loop principal de Pyxel
├── requirements.txt         # Dependencias del proyecto
└── README.md                # Documentación
```

## 🤝 Contacto

**Álvaro** - *Desarrollador de Software* 
* [Mi GitHub](https://github.com/alvaarocl)

---
⭐️ *Si este proyecto te ha parecido interesante, no olvides darle una estrella en GitHub para apoyar mi portafolio.*
