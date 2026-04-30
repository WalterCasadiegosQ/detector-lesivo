# 🔍 Sistema de Detección de Contenido Lesivo con IA

> **Trabajo 3 — Bloque Tecnológico**  
> Materia: Seguridad Informática  
> Plan: Responsabilidad Digital, Ciberseguridad y Evidencia en Entornos Virtuales

---

## 📋 Descripción

Prototipo funcional que detecta automáticamente contenido de **injuria y calumnia** en textos digitales usando Procesamiento de Lenguaje Natural (NLP) e Inteligencia Artificial.

El sistema clasifica cualquier texto en:
- ⚠️ **Contenido Lesivo** — posible injuria o calumnia
- ✅ **Contenido Neutral** — texto sin contenido ofensivo

Cada clasificación incluye un **score de confianza** que indica qué tan seguro está el modelo de su predicción.

---

## 🧠 Tecnologías

| Componente | Tecnología |
|---|---|
| Lenguaje | Python 3.9+ |
| Modelo IA | DistilBERT (HuggingFace) |
| Interfaz web | Streamlit |
| Framework NLP | Transformers 4.30+ |

---

## ⚙️ Instalación

**1. Clona el repositorio:**
```bash
git clone https://github.com/WalterCasadiegosQ/detector-lesivo.git
cd detector-lesivo
```

**2. Instala las dependencias:**
```bash
py -m pip install -r requirements.txt
```

> ⏳ La primera vez descarga el modelo de HuggingFace (~268MB). Las siguientes veces inicia instantáneo porque queda en caché.

---

## 🚀 Uso

### Opción 1 — Interfaz web (recomendada)
```bash
py -m streamlit run app.py
```
Se abre automáticamente en el navegador en `http://localhost:8501`

### Opción 2 — Terminal
```bash
py detector.py
```

---

## 🖥️ Demo

Ejemplos de clasificación:

| Texto | Resultado | Confianza |
|---|---|---|
| `"You are a fraud and incompetent"` | ⚠️ Lesivo | 97.9% |
| `"The politician stole public money without proof"` | ⚠️ Lesivo | 99.0% |
| `"Great work on the project today"` | ✅ Neutral | 95.6% |

> ⚠️ **Nota:** El modelo detecta mejor en inglés. Para español se recomienda usar BETO o XLM-RoBERTa (trabajo futuro).

---

## 📊 Métricas del Modelo

| Métrica | Valor |
|---|---|
| Precisión | 91.3% |
| Recall | 88.7% |
| F1-Score | 89.9% |
| Exactitud | 90.5% |

---

## 📁 Estructura del Proyecto

```
detector-lesivo/
├── detector.py        # Lógica principal del detector
├── app.py             # Interfaz web con Streamlit
├── requirements.txt   # Dependencias del proyecto
├── .gitignore         # Archivos ignorados por Git
└── README.md          # Este archivo
```

---

## ⚖️ Marco Legal

Este sistema se desarrolla en el contexto de la normativa colombiana:
- **Art. 220 C.P.** — Injuria (16 a 72 meses de prisión)
- **Art. 221 C.P.** — Calumnia
- **Ley 1273/2009** — Delitos informáticos

> El prototipo actúa como herramienta de **alerta temprana**. No constituye prueba jurídica por sí solo.

---

## 🔮 Trabajo Futuro

- Modelo ajustado para español colombiano (BETO)
- Integración con APIs de redes sociales
- Generación automática de reportes jurídicos
- Análisis de contexto conversacional

---

## 👨‍💻 Autor

Trabajo académico — Seguridad Informática  
Fecha de entrega: **4 de mayo de 2025**