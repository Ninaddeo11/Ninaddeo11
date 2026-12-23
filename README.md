<!-- ═══════════════════════════════════════════════════════════════════
     NINAD_OS // SECURITY RESEARCH TERMINAL
     Palette: graphite #0B0E13 · neon green #00F5A0 · cyan #22D3EE · navy #0A1424
     ═══════════════════════════════════════════════════════════════════ -->

<div align="center">

<img src="assets/ninad_os/hero.svg" width="100%" alt="NINAD_OS — Ninad Deo · Security Researcher // AI Builder // Systems Engineer"/>

<br/>

<a href="https://github.com/Ninaddeo11">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=2800&pause=900&color=00F5A0&center=true&vCenter=true&width=760&lines=Researching+Cybersecurity.;Building+Intelligent+Security+Systems.;Exploring+Post-Quantum+Cryptography.;Engineering+AI-Powered+Threat+Intelligence.;Breaking+Systems+Responsibly.+Building+Them+Securely." alt="Typing SVG"/>
</a>

<br/>

[![Portfolio](https://img.shields.io/badge/portfolio-buildwithsummersalt.in-00F5A0?style=flat-square&labelColor=0B0E13&logo=googlechrome&logoColor=00F5A0)](https://www.buildwithsummersalt.in/)
[![LinkedIn](https://img.shields.io/badge/linkedin-summersalt-22D3EE?style=flat-square&labelColor=0B0E13&logo=linkedin&logoColor=22D3EE)](https://www.linkedin.com/in/summersalt/)
[![ORCID](https://img.shields.io/badge/orcid-0009--0009--1191--0468-A6CE39?style=flat-square&labelColor=0B0E13&logo=orcid&logoColor=A6CE39)](https://orcid.org/0009-0009-1191-0468)
[![Email](https://img.shields.io/badge/mail-ninaddeo11%40gmail.com-00F5A0?style=flat-square&labelColor=0B0E13&logo=gmail&logoColor=00F5A0)](mailto:ninaddeo11@gmail.com)
<img src="https://komarev.com/ghpvc/?username=Ninaddeo11&label=profile+views&color=00F5A0&style=flat-square" alt="Profile views"/>

</div>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `01` — SYSTEM IDENTITY

> **Researching Security. Building Intelligence. Engineering Systems.**

I work where **cybersecurity, AI and systems engineering** overlap. That means temporal threat graphs, AI-assisted EDR, post-quantum migration tooling, adversarially robust models for industrial control systems, and the full-stack platforms that put this work in front of analysts. I'm also an IEEE student leader, and I present the research as well as building it.

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `02` — WHOAMI

```yaml
$ whoami --verbose

name:        Ninad Deo
location:    Pune, India
pronouns:    he/him
headline:    Security Researcher | Full-Stack Developer | IEEE Student Leader
education:   B.Tech, Cyber Security (in progress) · SSPU, Pune
operating:   [offensive security, defensive engineering, threat intelligence]
building:    [security automation, AI-assisted SOC tooling, intelligent systems]
researching: [post-quantum cryptography, ICS/SCADA security, adversarial ML]
status:      open to internships & research collaborations
```

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `03` — CURRENT RESEARCH & FOCUS

```console
$ ps aux --research

PID   THREAD                                   CONTEXT
101   Temporal threat correlation              KaalChkra: physical + device + network events → explainable incidents
102   Post-quantum migration                   QShield (accepted, BRAINCON) · Q-TRACE (SIH 2026)
103   Adversarially robust ICS maintenance     ACDI-ICS (presented, IRAI 2026) · ASFG-ICS (ongoing)
104   Explainable threat intelligence          DarkSentinel: STIX 2.1 graphs, SHAP-explained risk
105   Federated learning security              Backdoor attack/defence benchmarking (IEEE CS GSC 2026)
```

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `04` — FLAGSHIP PROJECTS

<table>
<tr>
<td colspan="2">

### ⏳ [KaalChkra](https://github.com/Ninaddeo11/KaalChkra-) — Temporal Threat Graph Engine
**Correlates physical access, device and network events into explainable incidents, with next-hop prediction and timeline replay.**

KaalChkra models a security investigation as a graph that evolves over time. It joins badge swipes, device telemetry and network events into one incident and keeps the rejected decoys and confidence dimensions visible. It predicts the likely next hop and lets an analyst scrub through the attack timeline at 1×–20×. Reports export as PDF, JSON and timeline files, with a SHA-256 manifest.

`FastAPI` `PostgreSQL 17` `Alembic` `NetworkX` `React` `Cytoscape.js` `Docker Compose` · **Status:** active development · [live demo](https://kaalchkra.vercel.app)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 👁️ [Divya-Drishti](https://github.com/Ninaddeo11/Divya-Drishti-)
**Road-safety intelligence for rural roads and highways.**

Breaks road geometry into 100 m segments, estimates curvature, and derives a simulated advisory speed and risk per bend. Includes an authority view, a driver simulation, and an in-browser dashcam hazard detector (YOLO11 on ONNX Runtime Web, with no frames uploaded).

`FastAPI` `XGBoost` `OSRM` `PostGIS` `React` `MapLibre` `ONNX` · research demo · [live](https://divya-drishti-zeta.vercel.app)

</td>
<td width="50%" valign="top">

### 🛡️ [ZORA](https://github.com/Ninaddeo11/ZORA)
**AI-powered EDR with attack-path intelligence.**

Ingests Nmap and OpenVAS scans, enriches CVEs through NVD, flags exploitability with CISA KEV, and correlates findings into attack paths. An AI SOC Copilot assists the analyst, and every remediation goes through a human approval queue.

`TypeScript` `React` `Fastify` `Supabase` `Llama 3.3` `ChromaDB` `NetworkX` `MITRE ATT&CK`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🕸️ [DarkSentinel](https://github.com/Ninaddeo11/DarkSential)
**Explainable, robustness-aware threat intelligence for IoT networks.**

Ingests threat-intel feeds into STIX 2.1 on a Neo4j graph with NLP extraction, then profiles devices and scores risk with SHAP explanations. It can quarantine devices, dry-run by default, and streams events to a real-time 3D command centre. All 8 build phases are complete.

`Python` `STIX 2.1` `Neo4j` `spaCy` `SHAP` `MQTT/TLS` `Three.js` · [live](https://darksential.vercel.app)

</td>
<td width="50%" valign="top">

### 🔐 Q-TRACE <sub>🔒 private</sub>
**Cryptographic discovery and post-quantum migration platform.**

Scans code, dependencies, SSH configuration, certificates and live TLS for quantum-vulnerable cryptography. It scores migration urgency with the Mosca inequality, recommends NIST FIPS 203/204/205 replacements, and exports a CycloneDX CBOM. Built for Smart India Hackathon 2026 (SIH26164, NTRO), where I was team lead of 6.

`React` `TypeScript` `FastAPI` `Semgrep` `SQLAlchemy` `CycloneDX` · [case study](https://www.buildwithsummersalt.in/work/q-trace)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🏭 [ACDI-ICS](https://github.com/Ninaddeo11/Predictive-Maintaince)
**Adversarial-conditioned diffusion for ICS failure synthesis.**

Conditional DDPMs generate physics-constrained, threat-informed failure sequences for industrial predictive maintenance. PGD-guided perturbations and TRADES training harden the models against sensor manipulation. Presented at IRAI 2026, Australia.

`PyTorch` `DDPM` `LSTM` `PGD` `TRADES` `SWaT / WADI` · research framework

</td>
<td width="50%" valign="top">

### 🎥 [Sentinel Grid](https://github.com/Ninaddeo11/GP---Camera-Control-)
**Integrated video management and analytics platform.**

Federates heterogeneous CCTV sources into a jurisdiction-scoped PostGIS registry. Adds YOLO11 + ByteTrack detection, ANPR, cross-camera vehicle tracing, watchlist alerts, and evidence export with a SHA-256 chain of custody. Built for the Gujarat Police CCTV Hackathon 2026; I was lead of a team of 6.

`YOLO11` `ByteTrack` `PostGIS` `go2rtc` `WebSockets` `Grafana` · prototype

</td>
</tr>
</table>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `05` — COMPLETE PROJECT DIRECTORY

<sub>🔗 public repository · 🔒 private repository (no repo link; high-level description only) · 📄 research without a repository</sub>

#### Cybersecurity & Threat Intelligence

| Project | What it is | Stack |
|---|---|---|
| 🔒 **SCADA Sentinel Sim** | ICS/SCADA attack lab with digital-twin simulation, device telemetry, MITRE ATT&CK mapping and forensic artefacts | `React` `TypeScript` `Supabase` |
| 🔒 **CloudSecureAI** | AI-driven cloud threat modelling from architecture definitions, with threat verification and an SSDLC security gate | `React` `TypeScript` `Supabase Edge Functions` |
| 🔒 **IEEE CS Global Student Challenge 2026** | Solo entries in three tracks: federated-learning backdoor attack/defence benchmark (BadNets, DBA, Neurotoxin vs FLTrust, FLAME); CI/CD workflow vulnerability discovery *(in progress)*; data-centre job failure prediction *(in progress)* | `PyTorch` `Python` |

#### AI, ML & Research

| Project | What it is | Stack |
|---|---|---|
| 🔗 [**Drivable Space Segmentation**](https://github.com/Ninaddeo11/Drivable-Space-Segmentation) | U-Net (7.7M params) trained from scratch on nuScenes for L4 free-space detection, reaching **0.9489 mIoU** at **43+ FPS** on an RTX 4060. Built for the MAHE Mobility Hackathon | `PyTorch` `OpenCV` `Flask` |
| 🔒 **PhishGuard AI** | Malicious-URL detection: a neural network over 30 lexical and host features, with SHAP explanations for each verdict | `Keras` `FastAPI` `Next.js` |

#### Cryptography & Post-Quantum Security

| Project | What it is | Stack |
|---|---|---|
| 🔒 **Q-TRACE** | See flagship above: cryptographic inventory, Mosca risk scoring and CBOM export | `FastAPI` `Semgrep` `CycloneDX` |
| 📄 **QShield** | Research: AI-assisted decision support for enterprise PQC migration (paper accepted at BRAINCON) | research |

#### Full-Stack Applications & Platforms

| Project | What it is | Stack |
|---|---|---|
| 🔒 **TRAIN × BRAINCON** | Unified academic platform combining journal management (TRAIN) with conference workflows (BRAINCON): multi-tenant admin, submissions, and automated paper analysis | `React` `TypeScript` `Supabase` `Python` |
| 🔒 **KRATOS** | Multi-branch gym ERP covering members, subscriptions, attendance, trainers, invoicing, leads, and diet and workout plans | `Next.js` `Prisma` `PostgreSQL` |
| 🔒 **Smart Eco Conferences** | Conference listing and submission interface | `React` `TypeScript` `shadcn/ui` |
| 🔒 **Saporifer Catering** | Static brand landing page for a catering business | `HTML` `CSS` |
| 🔒 [**Personal Website**](https://www.buildwithsummersalt.in/) | Fully prerendered editorial portfolio whose content model refuses to publish a claim it can't back | `React 19` `React Router 7` `MDX` `Playwright` |

#### Community & Open Source

| Project | What it is | Stack |
|---|---|---|
| 🔗 [**IEEE JCTS Pune Chapter**](https://github.com/Ninaddeo11/IEEE-Pune-Section-JCTS-) | Chapter website and administrator CMS: public chapter, event and activity pages backed by an authenticated content API | `React 19` `Express 5` `Prisma` `PostgreSQL` |
| 🔒 **Hack4Humanity Portal** | Operations portal for Hack4Humanity 2026, handling team registration, multi-round submissions, judging and scoring, with admin review | `Next.js` `Supabase` `Resend` |

<div align="center"><sub>Full list → <a href="https://github.com/Ninaddeo11?tab=repositories">github.com/Ninaddeo11?tab=repositories</a> · case studies → <a href="https://www.buildwithsummersalt.in/work">buildwithsummersalt.in/work</a></sub></div>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `06` — RESEARCH & PUBLICATIONS

| Status | Work | Venue |
|---|---|---|
| ![accepted](https://img.shields.io/badge/accepted-00F5A0?style=flat-square&labelColor=0B0E13) | **QShield:** *AI-Assisted Decision Support for Enterprise Post-Quantum Cryptography Migration* | BRAINCON, Vietnam |
| ![presented](https://img.shields.io/badge/presented-22D3EE?style=flat-square&labelColor=0B0E13) | **ACDI-ICS:** *AI-Assisted Cyber Defense for Industrial Control Systems*, with Shradha Chavan. Developed at the IEEE IES Hackathon | IRAI 2026, Australia |
| ![ongoing](https://img.shields.io/badge/ongoing-6B7A90?style=flat-square&labelColor=0B0E13) | **ASFG-ICS:** *Adversarial-Aware Synthetic Failure Generation for Robust Predictive Maintenance in Industrial Control Systems* | research direction |
| ![ongoing](https://img.shields.io/badge/ongoing-6B7A90?style=flat-square&labelColor=0B0E13) | **DarkSentinel:** explainable, robustness-aware AI for cyber threat intelligence extraction and prioritisation | research direction |

<sub>Research index → <a href="https://www.buildwithsummersalt.in/research">buildwithsummersalt.in/research</a> · <a href="https://orcid.org/0009-0009-1191-0468">ORCID 0009-0009-1191-0468</a></sub>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `07` — EXPERIENCE & LEADERSHIP

<table>
<tr>
<td width="50%" valign="top">

#### ▸ Security Experience

**Security Associate Intern** · OffSecDiary<br/>
<sub>VAPT · OSINT · malware analysis support · OWASP and API security · technical reporting</sub>

**Security Researcher Intern** · BloggersCon Vision Pvt. Ltd.<br/>
<sub>Web application VAPT · reconnaissance and attack-surface mapping · vulnerability validation · remediation reports</sub>

</td>
<td width="50%" valign="top">

#### ▸ Leadership & Community

**Cybersecurity Lead** · GDG on Campus SSPU <sub>`current`</sub><br/>
**Vice Chair** · IEEE SIGHT Pune Section<br/>
**Social Media Head** · IEEE Pune Section SAC<br/>
**Interim Chair** · IEEE Student Branch SSPU<br/>
**Student Executive Lead** · IEEE Eu-Reka <sub>`2026`</sub><br/>
**Pilot Coordinator & Ambassador** · IEEE YESIST12 <sub>`2026`</sub>

<sub>Speaker at IEEE Praxis and GDG Tech Horizon 2026 · anchor for the Eu-Reka track at the IEEE Pune Section Congress</sub>

</td>
</tr>
</table>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `08` — ACHIEVEMENTS

```diff
+ 1st Position — Cybersecurity Track, IEEE AISYWLC 2025 (representing SSPU)
+ Paper accepted — QShield, BRAINCON, Vietnam
+ Presented — ACDI-ICS at IRAI 2026, Australia
+ Internal hackathon recognition — Smart India Hackathon 2026 (SIH26164, NTRO) · Q-TRACE
+ Cross-border sprint — UNESCO × University of Manchester (AI in education)
```

<sub>Also built at: Gujarat Police CCTV Hackathon 2026 (Sentinel Grid) · MAHE Mobility Hackathon (Drivable Space Segmentation) · IEEE CS Global Student Challenge 2026 · Hack4Humanity 2026 (operations portal)</sub>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `09` — TECH STACK

<div align="center">

**Languages**<br/>
<img src="https://skillicons.dev/icons?i=python,ts,js,bash,html,css&theme=dark" height="48" alt="Languages"/>

**Frontend**<br/>
<img src="https://skillicons.dev/icons?i=react,nextjs,vite,tailwind,threejs&theme=dark" height="48" alt="Frontend"/>

**Backend & Data**<br/>
<img src="https://skillicons.dev/icons?i=fastapi,nodejs,express,flask,prisma,postgres,sqlite,supabase&theme=dark" height="48" alt="Backend and data"/>

**AI / ML**<br/>
<img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv&theme=dark" height="48" alt="AI and ML"/>

**Infra & DevOps**<br/>
<img src="https://skillicons.dev/icons?i=docker,githubactions,linux,nginx,grafana,prometheus,vercel,git&theme=dark" height="48" alt="Infrastructure"/>

**Security Tooling**<br/>
![Nmap](https://img.shields.io/badge/Nmap-0B0E13?style=flat-square&logo=nmap&logoColor=00F5A0)
![OpenVAS](https://img.shields.io/badge/OpenVAS-0B0E13?style=flat-square&logo=greenbone&logoColor=00F5A0)
![Burp Suite](https://img.shields.io/badge/Burp_Suite-0B0E13?style=flat-square&logo=burpsuite&logoColor=00F5A0)
![Kali Linux](https://img.shields.io/badge/Kali_Linux-0B0E13?style=flat-square&logo=kalilinux&logoColor=00F5A0)
![Semgrep](https://img.shields.io/badge/Semgrep-0B0E13?style=flat-square&logo=semgrep&logoColor=00F5A0)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE_ATT%26CK-0B0E13?style=flat-square&logoColor=00F5A0)
![Neo4j](https://img.shields.io/badge/Neo4j-0B0E13?style=flat-square&logo=neo4j&logoColor=22D3EE)
![OWASP](https://img.shields.io/badge/OWASP-0B0E13?style=flat-square&logo=owasp&logoColor=22D3EE)

<sub>Tools I've shipped projects with. Depth varies; the projects above show where it's deepest.</sub>

</div>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `10` — GITHUB ANALYTICS

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=Ninaddeo11&show_icons=true&include_all_commits=true&count_private=true&hide_border=true&bg_color=0B0E13&title_color=00F5A0&icon_color=22D3EE&text_color=C9D1D9&ring_color=00F5A0" height="165" alt="GitHub stats"/>
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Ninaddeo11&layout=compact&langs_count=8&hide_border=true&bg_color=0B0E13&title_color=00F5A0&text_color=C9D1D9" height="165" alt="Top languages"/>

<img src="https://github-readme-streak-stats.herokuapp.com/?user=Ninaddeo11&hide_border=true&background=0B0E13&stroke=1F2A3A&ring=00F5A0&fire=22D3EE&currStreakNum=FFFFFF&sideNums=FFFFFF&currStreakLabel=00F5A0&sideLabels=C9D1D9&dates=6B7A90" alt="GitHub streak"/>

</div>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `11` — CONTRIBUTION SNAKE

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ninaddeo11/Ninaddeo11/output/github-contribution-grid-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Ninaddeo11/Ninaddeo11/output/github-contribution-grid-snake.svg"/>
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/Ninaddeo11/Ninaddeo11/output/github-contribution-grid-snake-dark.svg"/>
</picture>

</div>

<img src="assets/ninad_os/divider.svg" width="100%" alt=""/>

## `12` — CONNECT

<div align="center">

| Channel | Address |
|:---:|:---|
| 🌐 Portfolio | [buildwithsummersalt.in](https://www.buildwithsummersalt.in/) |
| 💼 LinkedIn | [in/summersalt](https://www.linkedin.com/in/summersalt/) |
| 🧬 ORCID | [0009-0009-1191-0468](https://orcid.org/0009-0009-1191-0468) |
| ✉️ Email | [ninaddeo11@gmail.com](mailto:ninaddeo11@gmail.com) |
| 📸 Instagram | [@summersalt1.0](https://www.instagram.com/summersalt1.0/) |

<img src="assets/ninad_os/footer.svg" width="100%" alt="Session end. Always open to research collaborations."/>

<sub><code>NINAD_OS v2.0</code> · Building intelligent systems at the intersection of cybersecurity, AI and engineering.</sub>

</div>
