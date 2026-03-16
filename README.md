# Multi-Agent Intelligent Routing System for SaaS Support

## Overview

Este proyecto implementa un sistema multi-agente de routing inteligente para consultas de clientes en una empresa SaaS.

El sistema recibe preguntas de usuarios, clasifica automáticamente la intención de la consulta y enruta la pregunta hacia un agente especializado que responde utilizando RAG (Retrieval-Augmented Generation) basado en documentación interna de la empresa.

Además, el sistema incluye observabilidad completa con Langfuse y un evaluador automático de calidad de respuestas, permitiendo monitorear el comportamiento del sistema y medir la calidad de las respuestas generadas.

El proyecto simula un escenario real de AI Engineering aplicado a soporte empresarial, donde diferentes departamentos gestionan distintos tipos de consultas.

## Problem Statement

En empresas SaaS medianas, el equipo de soporte recibe consultas relacionadas con múltiples áreas como:
- Recursos Humanos
- Soporte Técnico
- Finanzas

El problema es que muchas consultas son mal clasificadas o enviadas al equipo incorrecto, lo que genera:
- retrasos en la resolución
- mayor carga operativa
- mala experiencia del cliente

Este sistema soluciona ese problema mediante:
- Clasificación automática de intención
- Routing inteligente a agentes especializados
- Respuestas basadas en documentación interna
- Observabilidad completa del flujo de ejecución
- Evaluación automática de calidad de respuestas

## System Architecture

El sistema sigue una arquitectura de multi-agent orchestration con RAG especializado por dominio.

Flujo de ejecución:

```bash
User Query
↓
Intent Classifier (LLM)
↓
Router
↓
Specialized RAG Agent
↓
Pinecone Vector Retrieval
↓
LLM Answer Generation
↓
Langfuse Observability
↓
Automatic Evaluation
```

Componentes principales:

- **Intent Classifier**: Clasifica la consulta del usuario en uno de los departamentos.
- **Router**: Decide qué agente especializado debe responder.
- **RAG Agents**: Agentes especializados que consultan documentación interna.
- **Vector Database (Pinecone)**: Almacena embeddings de los documentos de conocimiento.
- **Langfuse**: Proporciona tracing completo del workflow.
- **Evaluator Agent**: Evalúa automáticamente la calidad de cada respuesta.

## Project Structure

```bash
multi-agent-routing-system
│
├── data
│ ├── hr_docs
│ ├── tech_docs
│ └── finance_docs
│
├── src
│ ├── agents
│ │ ├── hr_agent.py
│ │ ├── tech_agent.py
│ │ └── finance_agent.py
│ │
│ ├── rag
│ │ ├── rag_pipeline.py
│ │ ├── retriever_factory.py
│ │ └── ingest_documents.py
│ │
│ ├── routing
│ │ ├── intent_classifier.py
│ │ └── router.py
│ │
│ ├── observability
│ │ └── langfuse_config.py
│ │
│ ├── evaluation
│ │ ├── evaluator.py
│ │ └── run_batch_evaluation.py
│ │
│ ├── orchestrator.py
│ ├── multi_agent_system.py
│ └── config.py
│
├── test_queries.json
├── requirements.txt
├── .env.example
└── README.md
```

## Technologies Used

- Python
- LangChain
- OpenAI API
- Pinecone Vector Database
- Langfuse Observability
- Retrieval Augmented Generation (RAG)

## Installation

1. Clone the repository

```bash
git clone <repository_url>
cd multi-agent-routing-system
```

2. Create virtual environment

```bash
python -m venv .venv
```

Activate the environment:

Windows

```bash
.venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file using `.env.example` as template.

```bash
OPENAI_API_KEY=your-openai-key

PINECONE_API_KEY=your-pinecone-key
PINECONE_INDEX_NAME=multi-agent-routing

LANGFUSE_PUBLIC_KEY=pk-lf-xxxx
LANGFUSE_SECRET_KEY=sk-lf-xxxx
LANGFUSE_HOST=https://us.cloud.langfuse.com
```

## Data Ingestion

Los documentos internos deben convertirse en embeddings y cargarse en Pinecone.

Ejecutar:

```bash
python -m src.rag.ingest_documents
```

Esto:
- carga los documentos
- los divide en chunks
- genera embeddings
- los almacena en Pinecone

## Running the System

Para ejecutar el sistema interactivo:

```bash
python -m src.multi_agent_system
```

Ejemplo de consulta:

```bash
¿Cómo configuro el VPN?
```

El sistema:
- clasifica la consulta
- selecciona el agente correcto
- recupera documentos relevantes
- genera una respuesta basada en ellos

## Observability with Langfuse

Langfuse captura automáticamente:
- ejecución del LLM
- prompts
- respuestas
- latencias
- tokens

Además, el orquestador registra observaciones como:

```bash
user_query
intent_classification
routing_decision
agent_execution
```

Esto permite depurar:
- errores de clasificación
- retrieval incorrecto
- respuestas deficientes

## Automatic Evaluation (Bonus)

Se implementa un Evaluator Agent que puntúa cada respuesta en tres dimensiones:
- Relevance
- Accuracy
- Completeness

Escala:

```bash
1 – 10
```

Esto permite detectar respuestas de baja calidad antes de llegar al usuario final.

## Batch Evaluation

Para evaluar el sistema con múltiples consultas:

```bash
python -m src.evaluation.run_batch_evaluation
```

El script:
- ejecuta cada query de `test_queries.json`
- genera respuestas
- evalúa cada respuesta
- calcula métricas promedio

Ejemplo de resultado:

```bash
Average relevance: 9.6
Average accuracy: 8.9
Average completeness: 9.1
```

## Design Decisions

### LLM-based Intent Classification
Se utiliza un LLM (`gpt-4o-mini`) para clasificar consultas en lugar de reglas o embeddings porque:
- **Pros**: mayor precisión semántica, robusto ante lenguaje natural, fácil de extender a nuevos dominios.
- **Cons**: mayor costo computacional, dependencia de API externa.

### Domain-specific RAG Agents
Cada agente tiene su propia base de conocimiento.
- **Pros**: reduce hallucinations, respuestas más precisas, conocimiento especializado.
- **Cons**: mayor complejidad de infraestructura, mantenimiento de múltiples colecciones.

### Pinecone Vector Database
- **Pros**: vector search altamente optimizado, filtrado por metadata, escalable en producción.
- **Cons**: dependencia de servicio externo, costos en producción.

### Langfuse Observability
- **Pros**: tracing completo de workflows, debugging de pipelines RAG, métricas de uso.
- **Cons**: requiere configuración adicional, dependencia de servicio externo.

## Future Improvements

Posibles mejoras del sistema:
- MMR Retrieval para mayor diversidad de contexto
- Métrica de Router Accuracy
- Evaluación automática continua en producción
- Cache de embeddings
- Streaming responses
- Expansión a más departamentos