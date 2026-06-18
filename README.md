# 🐍 Fundamentos de Python — Platzi

Ejercicios y apuntes del **Curso de Fundamentos de Python** de Platzi, completado el 18 de junio de 2026.

[![Platzi](https://img.shields.io/badge/Platzi-Certificado-98CA3F?style=flat&logo=platzi&logoColor=white)](https://platzi.com/@eduardoignaciodm/)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![GitLab](https://img.shields.io/badge/Portfolio-eduardodiazcode-FC6D26?style=flat&logo=gitlab&logoColor=white)](https://eduardodiazcode.gitlab.io)

---

## 📋 Contenido del curso

| Tema | Descripción |
|------|-------------|
| Variables y tipos de datos | `int`, `float`, `str`, `bool`, `complex` |
| Casting | Conversión explícita entre tipos con `int()`, `float()`, `str()`, `complex()` |
| Operadores | Aritméticos, incluyendo `//` (división entera) y `**` (potencia) |
| Control de flujo | `if`, `elif`, `else`, y la sentencia `match` (Python 3.10+) |
| Bucles | `for`, `while`, y control con `break` / `continue` |
| Funciones | Definición, parámetros, `return`, y scope de variables |
| Módulos | `import módulo` vs `from módulo import función` |
| Terminal interactiva | REPL de Python, `exit()`, ejecución de scripts |
| Variables de entorno | Diferencia entre variables de Usuario y de Sistema en Windows |
| Entorno de desarrollo | Configuración de VS Code con extensiones Python, Pylance y Jupyter |
| `__name__ == '__main__'` | Punto de entrada en proyectos con múltiples módulos |

---

## 🗂️ Estructura del repositorio

```
fundamentos-python/
│
├── variables/          # Tipos de datos y casting
├── operadores/         # Operadores aritméticos y de asignación
├── control_flujo/      # if, match, loops
├── funciones/          # Definición y uso de funciones
├── modulos/            # import y from...import
└── README.md
```

---

## 💡 Conceptos clave aprendidos

```python
# División entera vs división normal
21 / 2   # → 10.5
21 // 2  # → 10

# Casting — complex no acepta conversión directa a float
mi_complejo = 4 + 7j
mi_complejo.real  # → 4.0
mi_complejo.imag  # → 7.0

# Módulos: con prefijo vs sin prefijo
import math
math.sqrt(16)        # con prefijo

from math import sqrt
sqrt(16)             # sin prefijo

# Punto de entrada en proyectos multi-módulo
if __name__ == '__main__':
    main()
```

---

## 🛠️ Entorno de desarrollo

- **SO:** Windows 11 + WSL Fedora 44
- **Shell:** zsh + Oh My Zsh + Powerlevel10k
- **IDE:** VS Code / Kiro IDE
- **Python:** 3.x (gestionado con `pyenv`)

---

## 👨‍💻 Autor

**Eduardo Ignacio Díaz Mollocondo**
Ingeniero en Energías Renovables — en transición hacia Data Engineering

🌐 [Portfolio](https://eduardodiazcode.gitlab.io) · 🦊 [GitLab](https://gitlab.com/eduardodiazcode) · 📚 [Platzi](https://platzi.com/@eduardoignaciodm/)