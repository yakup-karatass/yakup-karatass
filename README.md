## Yakup Karataş

**AI Engineer** · LLM agents, simulation engines, robotics and embedded systems

Computer Engineering student at Gazi University (3rd year), based in Turkey. I build software end to end, from trained models and backend services down to microcontroller firmware, and I back my results with tests and measurements. Open to internships and junior roles.

[LinkedIn](https://www.linkedin.com/in/yakup-karatas/) · [Email](mailto:karatass.yakup@gmail.com) · [PyPI](https://pypi.org/project/tiesta/)

---

### Selected work

**[Tiesta](https://github.com/yakup-karatass/tiesta)** · Local AI coding agent, published on PyPI<br>
An autonomous coding agent that runs fully on the developer's machine through Ollama. It explores a codebase, runs terminal commands and fixes build errors without sending code to an external API. A custom speculative paging architecture runs 7B models on 4 GB of VRAM, with a measured 3.6× throughput gain and 4.8× lower time to first token.<br>
<sub>Python · Ollama · LLM agents · memory-mapped I/O</sub>

**[RiskLens](https://github.com/yakup-karatass/Monte_Carlo_Service)** · Monte Carlo investment risk engine<br>
Runs 100,000 Monte Carlo scenarios in the browser within seconds and reports every result with a confidence interval and a reproducible fingerprint. The Rust engine is compiled to WebAssembly and gives bit-identical results across any number of Web Workers. It is cross-checked against an independent Python implementation, backtested on 1926–2025 market data and covered by more than 750 automated tests.<br>
<sub>Rust · WebAssembly · TypeScript · React · Python · CI/CD</sub>

**[CRISPR Off-Target Search](https://github.com/yakup-karatass/bioinformatics_project)** · Genome search with deep learning, team of two<br>
Designs CRISPR-Cas9 guides from a gene symbol, finds every near-match in a genome with an FM-index, and scores each site's risk with MIT, CFD and a CNN-BiLSTM model trained for the project. Results are shown in an interactive genome browser.<br>
<sub>C++ (SeqAn3) · PyTorch · FastAPI · Celery · Redis · Docker</sub>

**[NodeFlow](https://github.com/yakup-karatass/NodeFlow)** · Knowledge graphs from documents<br>
Turns a PDF into an interactive 2D/3D knowledge graph: an LLM (Llama 3.3 70B) extracts entities and relationships, and a what-if mode shows how the graph changes when one entity is swapped for another.<br>
<sub>Next.js · TypeScript · FastAPI · .NET 9 · PostgreSQL · Docker</sub>

**[Autonomous Dash Tracker](https://github.com/yakup-karatass/Otonomous_Dash_Tracker)** · Self-driving vehicle in simulation<br>
A ROS 2 / Gazebo vehicle that follows lanes, overtakes a slower car, avoids cones and stops at a crossing using classical computer vision only. It completes the full mission in day, night and fog conditions.<br>
<sub>ROS 2 · Gazebo · OpenCV · Python · C++ · Qt</sub>

**[Secure Routing for MANETs](https://github.com/yakup-karatass/finishing_project)** · Graduation project<br>
Security-aware routing for wireless ad-hoc networks that combines fuzzy-logic risk scoring with a multi-agent reinforcement learning (MAPPO) next-hop selector, evaluated on live UDP nodes in Docker.<br>
<sub>C++20 · Python · reinforcement learning · fuzzy logic · Docker</sub>

<details>
<summary>Other projects</summary>
<br>

| Project | Description | Stack |
|---|---|---|
| [Solar-Powered Smart Irrigation](https://github.com/yakup-karatass/Solar_Powered_Smart_Irrigation_System) | IoT irrigation platform with firmware, ML decision engine, web and Android apps (project lead) | ESP32, Spring Boot, PostgreSQL, Flask, Android |
| [ScamHunter](https://github.com/yakup-karatass/scamhunter) | Deepfake voice and phishing SMS detection (team project) | BERT, ONNX, .NET 9, React Native |
| [AI Knowledge Assistant](https://github.com/yakup-karatass/attimo_use_case) | Retrieval-augmented Q&A over uploaded documents, with source citations | LangChain, ChromaDB, Streamlit |
| [Bridge.ai](https://github.com/yakup-karatass/ionet_hackathon) | Translates legacy code such as COBOL and Fortran into modern languages | Llama 4, Llama 3.3 |
| [YANKI](https://github.com/yakup-karatass/yanki) | Disaster response system: sensors under debris, survival scoring and rescue routing | Arduino, Flask, Streamlit, OSMnx |
| [Empty Parking Space Detector](https://github.com/yakup-karatass/Empty-Parking-Space-Detector) | Detects free parking spaces from an ESP32-CAM feed | YOLO11, ESP32-CAM |
| [Model Satellite Ground Station](https://github.com/yakup-karatass/ModelUyduArayuzu) | Ground station interface for the Teknofest 2025 Model Satellite competition | HTML, JavaScript |

</details>

---

### Competitions and hackathons

| Event | Project |
|---|---|
| Teknofest 2025 Model Satellite Competition | Ground station software, Simurg team |
| Turkcell Geleceğin Teknoloji Yıldızları | ScamHunter |
| Gazi University AI Club × io.net Hackathon 2025 | Bridge.ai |
| Tulpar Advance-Up Hackathon, Erzurum Technical University | YANKI |

---

### Technical skills

| Area | Technologies |
|---|---|
| AI / ML | PyTorch, Hugging Face, LangChain, Ollama, RAG, YOLO, OpenCV, ONNX |
| Systems | Rust, WebAssembly, C++20, C |
| Backend | Python (FastAPI, Flask), .NET, Spring Boot, PostgreSQL, Redis, Celery, Docker |
| Frontend and mobile | TypeScript, React, Next.js, React Native, Android (Java) |
| Robotics and embedded | ROS 2, Gazebo, ESP32, Arduino |
