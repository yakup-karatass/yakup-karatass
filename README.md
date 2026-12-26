# Hi, I'm Yakup

I'm an AI engineer and a final-year (4th year) Computer Engineering student at Gazi University in Turkey. I like building things all the way down: a model, the service around it, and sometimes the microcontroller it runs on. I care about proving that what I build works, so most of my projects ship with tests, benchmarks or a validation report.

I'm looking for internships and junior roles in AI, backend or robotics. The quickest way to reach me is [email](mailto:karatass.yakup@gmail.com) or [LinkedIn](https://www.linkedin.com/in/yakup-karatas/).

## What I've built

<table>
<tr>
<td width="50%" valign="top">

**[Tiesta](https://github.com/yakup-karatass/tiesta)**<br>
<sub>Python · Ollama · LLM agents</sub>

A coding agent that runs entirely on your own machine. It reads a codebase, runs commands and fixes build errors without sending code to an external API. My paging architecture runs 7B models on a 4 GB GPU, **3.6× faster** with **4.8× lower latency** to the first token.

`pip install tiesta`

</td>
<td width="50%" valign="top">

**[RiskLens](https://github.com/yakup-karatass/Monte_Carlo_Service)**<br>
<sub>Rust · WebAssembly · TypeScript · React</sub>

Answers "will my investment plan reach its goal?" by running **100,000 Monte Carlo scenarios in the browser** in a few seconds. The Rust engine gives bit-identical results on any number of threads, and **750+ tests** check it against an independent Python implementation and a century of market data.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[CRISPR Off-Target Search](https://github.com/yakup-karatass/bioinformatics_project)**<br>
<sub>C++ · PyTorch · FastAPI · Celery · Redis</sub>

Shows where a CRISPR guide might cut besides its target. A C++ FM-index searches the genome for near-matches, and three scorers, including a **CNN-BiLSTM model we trained**, rank each site's risk in an interactive genome browser. Built in a team of two.

</td>
<td width="50%" valign="top">

**[Autonomous Dash Tracker](https://github.com/yakup-karatass/Otonomous_Dash_Tracker)**<br>
<sub>ROS 2 · Gazebo · OpenCV · C++</sub>

A simulated car that follows lanes, overtakes a slower vehicle, avoids cones and stops at a crossing, **using classical computer vision only**. It finishes the full course in daylight, at night and in fog.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[NodeFlow](https://github.com/yakup-karatass/NodeFlow)**<br>
<sub>Next.js · FastAPI · .NET · PostgreSQL · Docker</sub>

Turns a PDF into an **interactive 3D knowledge graph**. An LLM extracts the entities and how they relate, and a what-if mode shows how the graph changes when you swap one entity for another.

</td>
<td width="50%" valign="top">

**[Secure Routing for Wireless Networks](https://github.com/yakup-karatass/finishing_project)**<br>
<sub>C++20 · Python · reinforcement learning</sub>

My graduation project. Devices in an ad-hoc network choose the next hop for each message using fuzzy-logic risk scores and a **multi-agent reinforcement learning** policy, tested on live nodes in Docker.

</td>
</tr>
</table>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it does |
|---|---|
| [Solar-Powered Smart Irrigation](https://github.com/yakup-karatass/Solar_Powered_Smart_Irrigation_System) | Waters plants only when the data says so: ESP32 firmware, an ML decision service, web and Android apps. I led the team. |
| [ScamHunter](https://github.com/yakup-karatass/scamhunter) | Flags deepfake voice calls and phishing SMS with BERT and ONNX models. Team project. |
| [AI Knowledge Assistant](https://github.com/yakup-karatass/attimo_use_case) | Answers questions from your own documents and cites its sources. |
| [Bridge.ai](https://github.com/yakup-karatass/ionet_hackathon) | Translates legacy code such as COBOL into modern languages. Hackathon project. |
| [YANKI](https://github.com/yakup-karatass/yanki) | Helps rescue teams find people under debris using sensor data and route planning. Hackathon project. |
| [Empty Parking Space Detector](https://github.com/yakup-karatass/Empty-Parking-Space-Detector) | Finds free parking spaces from an ESP32 camera with YOLO11. |
| [Model Satellite Ground Station](https://github.com/yakup-karatass/ModelUyduArayuzu) | Ground station software for the Teknofest 2025 Model Satellite competition. |

</details>

## Recently active

<!-- recent starts -->
- [finishing_project](https://github.com/yakup-karatass/finishing_project): Security-aware routing for wireless ad-hoc networks using fuzzy logic and multi-agent reinforcement learning <sub>(2026-12-26)</sub>
- [bioinformatics_project](https://github.com/yakup-karatass/bioinformatics_project): CRISPR-Cas9 guide design and genome-wide off-target search: C++ FM-index and a CNN-BiLSTM risk model <sub>(2026-12-25)</sub>
- [Otonomous_Dash_Tracker](https://github.com/yakup-karatass/Otonomous_Dash_Tracker): ROS 2 / Gazebo self-driving car: lane following, overtaking and obstacle avoidance with classical computer vision <sub>(2026-12-24)</sub>
- [Monte_Carlo_Service](https://github.com/yakup-karatass/Monte_Carlo_Service): RiskLens: Monte Carlo investment risk engine running 100,000 scenarios in the browser (Rust + WebAssembly) <sub>(2026-12-23)</sub>
- [usta](https://github.com/yakup-karatass/usta): A coding skill for Claude Code, Codex CLI and Antigravity CLI. Your lead writes code and tests, delegates parallel work in Git worktrees, and verifies the result. Works solo or with a team <sub>(2026-12-22)</sub>
<!-- recent ends -->

## Competitions

| Event | Project |
|---|---|
| Teknofest 2025 Model Satellite Competition | Ground station software for the Simurg team |
| Turkcell Geleceğin Teknoloji Yıldızları | ScamHunter |
| Gazi University AI Club × io.net Hackathon 2025 | Bridge.ai |
| Tulpar Advance-Up Hackathon, Erzurum Technical University | YANKI |

## Tools I use

**AI:** PyTorch, Hugging Face, LangChain, Ollama, YOLO, OpenCV, ONNX<br>
**Systems:** Rust, WebAssembly, C++, C<br>
**Backend:** Python (FastAPI, Flask), .NET, Spring Boot, PostgreSQL, Redis, Docker<br>
**Frontend and mobile:** TypeScript, React, Next.js, React Native, Android<br>
**Robotics:** ROS 2, Gazebo, ESP32, Arduino

---

<sub>The "Recently active" list updates itself every day through a [GitHub Action](.github/workflows/build.yml).</sub>
