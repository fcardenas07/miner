# Github Miner

Analiza repositorios públicos de GitHub (Python y Java), extrae nombres de funciones/métodos y muestra en tiempo real las palabras más utilizadas.

## Ejecución

Requiere Docker y Docker Compose:

```bash
docker compose up
```

Abrir en el navegador:

http://localhost:3000

## Arquitectura

* Miner: clona repositorios, extrae palabras
* Redis: cola de mensajes
* Visualizer: consume datos y muestra resultados en tiempo real

## Decisiones

* Arquitectura producer-consumer con Redis
* Procesamiento en streaming
* Clonado temporal de repos (sin persistencia)
