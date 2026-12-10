# 🧠 Mi camino a AI Engineering

Hola, soy Emi 👋 Soy **Frontend Developer** (React, Next.js, TypeScript) y estoy aprendiendo AI Engineering por mi cuenta.

Este repo es mi cuaderno de estudio público: acá subo el código que voy escribiendo, lo que aprendo en cada etapa y los proyectos que voy construyendo. Voy actualizándolo a medida que avanzo, así que si lo ves cambiar, es eso ✨

📍 [LinkedIn](https://www.linkedin.com/in/maria-emilia-quintana) · 💻 [GitHub](https://github.com/EmiQuintana)

> **Estoy en búsqueda laboral** como Frontend Developer. Si tu equipo está sumando IA a sus productos, escribime.

---

## 🎯 Por qué lo hago

Vengo del frontend y la mayoría de los productos con IA terminan en una interfaz. Quiero entender también lo que pasa del otro lado (backend, LLMs, evaluaciones) para poder construir productos completos, no solo la parte visual.

## 📚 Guía que sigo

Sigo la guía [ai-engineering-path](https://github.com/paulakunning/ai-engineering-path) de Paula Kunning, que ordena los temas desde Python hasta producción. ¡Gracias, Pau! 🙌

## 🗺️ Progreso

### 1. Python para devs de JavaScript

- [x] Entorno con `uv`, entornos virtuales y estructura de un proyecto
- [x] Sintaxis viniendo de JS: tipos, listas, diccionarios, clases, módulos, excepciones
- [x] Type hints y Pydantic
- [x] Pedidos HTTP con `httpx`
- [x] `async`/`await`
- [x] FastAPI
- [x] Tests con `pytest`
- [ ] Primera llamada a un LLM desde Python

### 2. Fundamentos de LLMs
- [ ] Tokens, ventana de contexto, parámetros y costos
- [ ] Prompting y salidas estructuradas
- [ ] Tool use (function calling)
- [ ] Streaming hasta el front
- [ ] Primeras evaluaciones

### 3. RAG y evaluaciones
- [ ] Embeddings, chunking y búsqueda por similitud
- [ ] Respuestas con citas a la fuente
- [ ] Evaluar recuperación y respuesta

### 4. Agentes y MCP
- [ ] Loop de un agente escrito a mano
- [ ] MCP: un servidor propio en Python

### 5. Producción
- [ ] Docker y deploy
- [ ] Evaluaciones en CI
- [ ] Control de costos

> Marco con ✅ lo que ya completé. Esta lista es la que voy actualizando.

---

## 📝 Qué aprendí hasta ahora

- **`uv`** simplifica mucho el manejo de entornos y dependencias comparado con lo que conocía del ecosistema JS.
- **Estructurar el proyecto** en módulos dentro de `src/ai_path` me recordó a organizar carpetas y componentes en un proyecto de React.
- **Excepciones**: manejar errores de forma explícita es parecido al `try/catch`, pero con jerarquía de clases.
- **Requests HTTP con `httpx`**: [completar con algo que te haya llamado la atención, por ejemplo cómo se compara con `fetch`].

---

## 🛠️ Cómo correr el proyecto

Necesitás [uv](https://docs.astral.sh/uv/) instalado.

```bash
git clone https://github.com/EmiQuintana/ai-path.git
cd ai-path
uv sync
uv run python -m ai_path   # [ajustá este comando según tu archivo de entrada]
```

---

## 📂 Estructura

```
ai-path/
├── src/ai_path/     # Código de los ejercicios
├── pyproject.toml   # Dependencias y configuración
├── uv.lock          # Versiones fijadas
└── README.md
```

---

## 🚀 Próximos pasos

1. Terminar la etapa 1: Pydantic, FastAPI y `pytest`.
2. Hacer mi primera llamada a un LLM desde Python.
3. Construir mi primer proyecto con evaluaciones publicadas: [definir cuál].

---

Si algo de lo que ves te sirvió, o tenés un consejo para alguien que viene del frontend, abrí un issue o escribime por [LinkedIn](https://www.linkedin.com/in/maria-emilia-quintana). ¡Se agradece! 🙌