# Project Structure

```
DataLens/
├── setup.sh                     ← One-click: installs Java, builds, launches
├── start.sh                     ← Quick start (pre-built JAR)
├── Dockerfile                   ← Multi-stage Docker build
├── render.yaml                  ← Render.com deployment config
├── sample.db                    ← SQLite demo database
│
├── backend/
│   ├── pom.xml                  ← Maven config + frontend-maven-plugin
│   ├── mvnw                     ← Maven Wrapper (no Maven install needed)
│   ├── settings-local.xml       ← Points to Maven Central directly
│   └── src/main/
│       ├── java/com/datalens/
│       │   ├── DataLensApplication.java
│       │   ├── config/
│       │   │   ├── CorsConfig.java          ← Dev CORS
│       │   │   └── SpaConfig.java           ← Static resource config
│       │   ├── controller/
│       │   │   ├── ConnectionController.java ← /api/connections
│       │   │   ├── SchemaController.java     ← /api/schema
│       │   │   └── QueryController.java      ← /api/query
│       │   ├── dto/                          ← Java Records (11 DTOs)
│       │   ├── service/
│       │   │   ├── ConnectionService.java    ← Pool lifecycle
│       │   │   ├── SchemaService.java        ← JDBC metadata introspection
│       │   │   └── QueryService.java         ← SQL execution
│       │   └── exception/
│       │       ├── ConnectionNotFoundException.java
│       │       └── GlobalExceptionHandler.java
│       └── resources/
│           └── application.properties
│
├── frontend/
│   ├── package.json
│   ├── vite.config.js           ← Dev proxy + build config
│   ├── index.html
│   └── src/
│       ├── main.jsx
│       ├── App.jsx              ← Layout + routing
│       ├── App.css              ← Light theme (Apple-inspired)
│       ├── api/client.js        ← Fetch wrapper
│       ├── context/AppContext.jsx ← useReducer state
│       └── components/
│           ├── ConnectionBar.jsx
│           ├── ConnectionModal.jsx
│           ├── Sidebar.jsx
│           ├── QueryEditor.jsx
│           ├── DataGrid.jsx
│           └── TableDetail.jsx
│
├── demo/
│   ├── presentation.html        ← Interactive slideshow
│   └── DEMO.md                  ← Step-by-step walkthrough
│
└── docs/
    ├── database-setup.md        ← How to set up each database
    ├── architecture.md          ← HLD, LLD, data flows, tech stack
    ├── api.md                   ← REST API reference
    ├── deployment.md            ← Docker + free cloud hosting
    └── project-structure.md     ← This file
```
