# Architecture overview

Conceptual view of the product, not a production deployment diagram.

```mermaid
flowchart TD
 A[Mobile client - Expo] --> B[FastAPI service]
 B --> C[Authentication and project management]
 B --> D[Editing instruction interpretation]
 D --> E[Video processing workflow]
 E --> F[Preview and export]
```

The mobile client collects media and editing intent. Backend services manage projects and coordinate processing. AI interpretation and media execution are distinct responsibilities, allowing validation before processing. Preview protection and export are separate concerns. Deployment topology, internal interfaces and proprietary orchestration are intentionally omitted.
