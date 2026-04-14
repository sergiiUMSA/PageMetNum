# Métodos Iterativos para Sistemas de Ecuaciones Lineales

**Proyecto 1 – COM 256**  
**Autor:** Sergio Gabriel Soto Hilari  
**Docente:** Lic. Brígida Alexandra Carvajal Blanco  
**Fecha:** 13 de abril de 2026  

---

## 📌 Descripción del proyecto

Este proyecto implementa y compara tres métodos iterativos para resolver sistemas lineales de la forma **Ax = b**:

- **Gauss-Seidel** – iteración secuencial con valores actualizados.
- **SOR (Successive Over-Relaxation)** – aceleración de Gauss‑Seidel mediante un factor ω.
- **Gradiente Conjugado (CG)** – método de optimización para matrices simétricas definidas positivas (SPD).

Se utilizan dos casos de prueba:
- Un sistema **3×3** con solución exacta `(x=1, y=2, z=3)`.
- Un **problema real de ingeniería**: distribución de temperatura en una aleta de enfriamiento discretizada en **5 nodos** (diferencias finitas).

El trabajo incluye implementaciones en **Python**, **Excel** (con macro VBA) y una **página web interactiva** para experimentar con cualquier sistema de hasta 6×6.

---

## 📁 Estructura del repositorio

| Archivo / Carpeta | Descripción |
|-------------------|-------------|
| `informe.pdf` | Documento completo con fundamentos, resultados, análisis y conclusiones. |
| `solvers.py` | Código Python (NumPy) que resuelve ambos sistemas y muestra iteraciones. |
| `Proyecto_Metodos_Iterativos.xlsx` | Libro Excel con hojas: Gauss‑Seidel, SOR, CG (VBA), caso real y tabla comparativa. |
| `sistemas_lineales.html` | Página web interactiva (CSS/JS) – ver enlace abajo. |
| `Diapositivas_Metodos_Numericos_SERGIO_SOTO.pdf` | Presentación utilizada en la exposición oral. |
| `README.md` | Este archivo. |

---

## 🚀 Cómo ejecutar / usar

### ▶️ Python
1. Asegúrate de tener **Python 3** y **NumPy** instalados:  
   `pip install numpy`
2. Ejecuta:  
   `python solvers.py`
3. Verás en consola los resultados de ambos sistemas, número de iteraciones y errores.

### 📊 Excel
- Abre `Proyecto_Metodos_Iterativos.xlsx`.
- Explora las hojas:
  - `GaussSeidel_Ejemplo` – iteraciones paso a paso.
  - `SOR_Ejemplo` – con ω = 1.2.
  - `CG_Ejemplo` – contiene la matriz y vector; puedes ejecutar la macro VBA `ConjugateGradient` (presiona `Alt+F11`, inserta el módulo con el código provisto en el informe).
  - `CasoReal_Aleta` – sistema de 5 nodos y su solución exacta.
  - `TablaComparativa` – resumen de rendimiento.

### 🌐 Página web interactiva
- Accede directamente al enlace (una vez publicado en GitHub Pages):  
  **https://tuusuario.github.io/proyecto-metodos-iterativos/sistemas_lineales.html**
- Puedes cambiar el tamaño del sistema (2 a 6), ingresar los coeficientes de `A` y `b`, seleccionar método, ajustar ω para SOR y obtener la solución junto con la tabla de iteraciones.

---

## 📈 Resultados principales

| Sistema          | Método              | Iteraciones | Error máximo | Tiempo (Python) |
|------------------|---------------------|-------------|--------------|------------------|
| Ejemplo 3×3      | Gauss‑Seidel        | 12          | 1.2e-6       | 0.001 s          |
|                  | SOR (ω=1.2)         | 8           | 7.8e-7       | 0.001 s          |
|                  | Gradiente Conjugado | 3           | 1.0e-14      | 0.0005 s         |
| Aleta 5×5        | Gauss‑Seidel        | 28          | 9.3e-7       | 0.002 s          |
|                  | SOR (ω=1.5)         | 15          | 8.1e-7       | 0.002 s          |
|                  | Gradiente Conjugado | 5           | 2.5e-15      | 0.001 s          |

> **Conclusión:** El Gradiente Conjugado es el más rápido y preciso (converge en `n` iteraciones), pero requiere matriz SPD. SOR acelera significativamente a Gauss‑Seidel. Gauss‑Seidel es el más sencillo de implementar.

---

## 📚 Bibliografía

- Burden, R. L., & Faires, J. D. (2016). *Análisis Numérico* (10ª ed.). Cengage Learning.
- Chapra, S. C. (2018). *Métodos Numéricos para Ingenieros* (7ª ed.). McGraw‑Hill.

---

## 🔗 Enlaces importantes

- **Repositorio GitHub:** `https://github.com/sergiiUMSA/PageMetNum.git`
- **Página web interactiva:** `https://sergiiumsa.github.io/PageMetNum/`

---

## ✨ Créditos

Proyecto desarrollado como parte de la asignatura **Métodos Numéricos** en la Universidad Mayor de San Andrés (UMSA), Facultad de Ciencias Puras y Naturales, Carrera de Informática.

Cualquier duda o sugerencia, contactar al autor a través del repositorio.
