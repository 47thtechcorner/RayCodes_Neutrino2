<div align="center">
  <a href="https://youtu.be/eZDBMGW2Qtw">
    <img src="https://img.youtube.com/vi/eZDBMGW2Qtw/0.jpg" alt="Neutrino 2: The 26B AI That Fits in 4.8GB Beating Qwen4?! (Review + Local Setup)">
  </a>
  <h3>📺 <a href="https://youtu.be/eZDBMGW2Qtw">Watch the full tutorial on YouTube</a></h3>
</div>

# Neutrino-2 — Local 26.4B Reasoning & Agent Pipeline

[![License](https://img.shields.io/badge/License-Fermion_Community_1.1-22D3EE?style=flat-square)](https://huggingface.co/FermionResearch/Neutrino-2)
[![Model Size](https://img.shields.io/badge/Weights-4.80_GB-F59E0B?style=flat-square)](https://huggingface.co/FermionResearch/Neutrino-2)
[![Accuracy](https://img.shields.io/badge/9--Task_Avg-86.97%25_(98.8%25_Retained)-10B981?style=flat-square)](https://www.fermionresearch.com/models/neutrino-2/)
[![Context](https://img.shields.io/badge/Fermion--KV-131K_Tokens-FFD400?style=flat-square)](https://www.fermionresearch.com/research/neutrino-2/)

> **Neutrino-2** by Fermion Research compresses a 26.4-billion-parameter looped reasoning model from 52.14 GB down to **4.80 GB**, retaining **98.8%** accuracy across nine benchmarks while running locally with **Fermion-KV** (131K context) and **Fermion Collider** (Apache-2.0).

---

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
|---|---|---|---|
| **Customer Complaint Detective** | Spots growing billing disputes and ranks fixes | Credit card complaint PDF with customer narratives | Prioritized action report with five fixes |
| **Store Order Leakage Finder** | Links late deliveries to angry buyer reviews | Store order table with seller delivery ratings | Seller intervention matrix and delay breakdown |
| **Global Market Expansion Ranker** | Weighs country growth against missing web data | Ten-year country growth brief with regional notes | Ranked market shortlist and risk warnings |

---

## 🚀 Quick Start (Windows PowerShell)

### Step 1: Setup Environment, Download Weights & Start Local Server

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process Bypass
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cu126
pip install -U fermion-research openai pypdf

fermion doctor
collider doctor
fermion chat neutrino-2
fermion serve neutrino-2 --kv auto
```

### Step 2: Run Production Pipeline

```powershell
python main.py
```

---

## 💡 Practical Use Cases

- 🛡️ **Offline Contract & Dispute Audits**: Keep sensitive customer complaints and legal records 100% local with zero cloud API fees.
- 🩺 **Zero-Config Hardware Diagnostics**: Run `fermion doctor` and `collider doctor` to verify drivers, weights, and runtime health before coding.
- ⚡ **Drop-In OpenAI SDK Replacement**: Point existing Python scripts to `http://127.0.0.1:8000/v1` to switch from cloud APIs to Neutrino-2.
- 📊 **Long-Context Codebase & CSV Analysis**: Use `--kv auto` and Fermion-KV to inspect large multi-file datasets without memory crashes.
- 💳 **Adjustable Thinking Budgets**: Dial `--effort` from `none` to `high` so simple queries answer instantly while complex math gets deep loops.

---

## 🗺️ Future Feature Roadmap

- 🔌 **MCP Server Presets**: Add ready-made stdio MCP configurations for local SQLite and browser automation inside Collider.
- 📈 **Automated Effort Routing**: Dynamically switch between `--effort low` and `--effort high` based on prompt complexity.
- 🧪 **Multi-File Olist Join Validator**: Add automatic primary-key cardinality checks before computing order-level averages.
- 🌐 **Interactive Studio Export**: Bundle one-click HTML report exports directly from `fermion studio`.

---

## 🔎 Keywords

`neutrino-2`, `neutrino ai`, `fermion research`, `fermion kv`, `neutrino 2 draft`, `inkling-2-mini`, `thinking machines lab`, `qwen4-35b-a3b`, `local reasoning model`, `looped reasoning ai`, `neutrino 2 setup`, `neutrino 2 benchmark`, `neutrino 2 python`, `open source agent`, `fermion-research`, `local ai coding`
