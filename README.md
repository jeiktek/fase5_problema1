# 🎓 UNAD - Fundamentos de Programación (Código: 213022)
## 📌 Fase 5: Evaluación Final POA — Problema 1

> **Solución Computacional:** Evaluación del Nivel de Compromiso de Clientes en Plataforma Digital  
> **Programa:** Ingeniería de Sistemas  
> **Escuela:** Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)  

---

## 📑 Tabla de Contenidos
- [Descripción del Proyecto](#-descripción-del-proyecto)
- [Reglas de Negocio y Lógica de Clasificación](#-reglas-de-negocio-y-lógica-de-clasificación)
- [Estructura del Código y Funciones](#-estructura-del-código-y-funciones)
- [Requisitos y Ejecución](#-requisitos-y-ejecución)
- [Ejemplo de Salida en Consola](#-ejemplo-de-salida-en-consola)
- [Entregables y Sustentación](#-entregables-y-sustentación)
- [Datos del Estudiante](#-datos-del-estudiante)

---

## 📋 Descripción del Proyecto

Este proyecto implementa una solución en **Python 3** para procesar y clasificar el comportamiento de navegación de los usuarios en una plataforma web. La información se almacena en una **matriz bidimensional** donde cada fila representa una sesión de usuario con los siguientes atributos:

$$\text{Sesión} = [\text{ID Cliente}, \text{Duración en Segundos}, \text{Número de Clics}]$$

El programa procesa iterativamente la matriz, determina la categoría de compromiso correspondiente a cada cliente y genera un informe estadístico consolidado.

---

## ⚖️ Reglas de Negocio y Lógica de Clasificación

La evaluación se efectúa mediante la función modular `clasificar_compromiso(duracion, clics)` según las reglas del Banco de Problemas:

| Nivel de Compromiso | Condición Lógica | Descripción |
| :---: | :---: | :--- |
| **🟢 ALTO** | `Duración > 180` **Y** `Clics > 8` | Sesiones prolongadas con alta interactividad. |
| **🔴 BAJO** | `Duración < 60` **O** `Clics < 3` | Sesiones breves o con muy poca interacción. |
| **🟡 MEDIO** | *Cualquier otro caso* | Sesiones con interacción moderada. |

---

## 🛠️ Estructura del Código y Funciones

El archivo ejecutable `solucion_problema1.py` está diseñado bajo el paradigma de programación estructurada y modular:

```text
solucion_problema1.py
├── clasificar_compromiso(duracion, clics)  --> Evalúa condiciones de negocio
├── generar_informe(matriz_sesiones)       --> Recorre la matriz e imprime la tabla
└── main()                                 --> Punto de entrada y matriz de prueba
```

### Detalle de Funciones:
1. **`clasificar_compromiso(duracion, clics)`**: Devuelve la cadena `"Alto"`, `"Medio"` o `"Bajo"`.
2. **`generar_informe(matriz_sesiones)`**: Procesa la matriz bidimensional, calcula los conteos por nivel e imprime en pantalla el informe estructurado.
3. **`main()`**: Contiene la matriz con 6 sesiones de prueba y ejecuta el flujo completo del programa.

---

## 🚀 Requisitos y Ejecución

### Prerrequisitos
- **Python 3.8** o superior instalado en el sistema.

### Pasos para Ejecutar

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/nombre-del-repositorio.git
   cd nombre-del-repositorio
   ```

2. **Ejecutar el programa:**
   ```bash
   python solucion_problema1.py
   ```

---

## 🖥️ Ejemplo de Salida en Consola

```text
============================================================
      INFORME DE COMPROMISO DE CLIENTES - PLATAFORMA DIGITAL      
============================================================
ID Cliente      | Duración (s)    | Clics      | Clasificación  
------------------------------------------------------------
CLI-101         | 240.0           | 12         | Alto           
CLI-102         | 45.0            | 6          | Bajo           
CLI-103         | 150.0           | 5          | Medio          
CLI-104         | 200.0           | 2          | Bajo           
CLI-105         | 195.0           | 10         | Alto           
CLI-106         | 90.0            | 4          | Medio          
============================================================
Resumen Consolidado:
 Total de sesiones analizadas: 6
  - Sesiones Alto Compromiso:  2
  - Sesiones Medio Compromiso: 2
  - Sesiones Bajo Compromiso:  2
============================================================
```
