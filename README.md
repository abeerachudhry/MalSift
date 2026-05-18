# 🛡️ MalSift
## Static Malware Analysis & AI-Based Threat Detection Framework

MalSift is an intelligent static malware analysis framework developed to analyze Windows Portable Executable (PE) files and detect suspicious or malicious behavior using cybersecurity techniques and machine learning algorithms.

The framework performs malware inspection **without executing uploaded files**, making the analysis process safer and more secure.

MalSift combines:

- Static malware analysis
- PE file inspection
- IOC extraction
- Entropy analysis
- YARA signature scanning
- AI-powered malware classification

The project demonstrates how Artificial Intelligence and Cybersecurity can be integrated into a modern malware detection pipeline.

---

# 🚀 Features

✅ Static malware analysis  
✅ AI-based malware classification  
✅ PE header inspection  
✅ Hash generation (MD5 & SHA256)  
✅ String extraction from binaries  
✅ IOC extraction (IPs, URLs, Domains)  
✅ Entropy analysis for obfuscation detection  
✅ YARA rule scanning  
✅ SOC-style cybersecurity dashboard  
✅ Downloadable forensic intelligence reports  
✅ Real-time risk classification engine  

---

# 🧠 AI & Machine Learning

MalSift integrates machine learning for intelligent malware prediction.

## Dataset Used
- EMBER 2018 Malware Dataset

## Machine Learning Algorithm
- Random Forest Classifier

## Feature Engineering
The system extracts numerical PE features including:

- Byte histograms
- Section metadata
- Import/export information
- String statistics
- PE structural features

## Risk Classification

---

# ⚙️ System Workflow

## 1️⃣ File Upload
The user uploads a suspicious `.exe` file through the Streamlit dashboard.

## 2️⃣ Static Analysis
The framework performs:

- Hash analysis
- PE analysis
- String extraction
- IOC extraction
- Entropy calculation
- YARA signature scanning

## 3️⃣ AI Prediction
The machine learning engine predicts:

- Malware probability
- Benign probability
- Final threat level

## 4️⃣ Report Generation
MalSift generates downloadable forensic intelligence reports.

---

# 🔍 Static Analysis Modules

## 🔐 Hash Analysis
Generates:
- MD5 Hash
- SHA256 Hash

Purpose:
- File fingerprinting
- Malware identification
- Threat intelligence correlation

---

## 📦 PE File Analysis
Extracts:
- Entry Point
- Image Base
- Imported APIs
- PE structural metadata

Purpose:
- Binary behavior inspection
- Suspicious API detection

---

## 🧵 String Extraction
Extracts readable strings including:
- URLs
- Registry paths
- Commands
- API names

Purpose:
- Discover hidden malware indicators

---

## 🌐 IOC Extraction
Detects:
- IP addresses
- Domains
- URLs

Purpose:
- Threat intelligence investigation
- C2 communication detection

---

## 📊 Entropy Analysis
Measures randomness inside executable files.

High entropy may indicate:
- Packing
- Encryption
- Obfuscation

---

## 🧬 YARA Signature Scanning
Uses YARA rules for:
- Signature-based malware detection
- Threat family identification

---

# 🖥️ Dashboard Features

MalSift includes a modern SOC-style cybersecurity dashboard featuring:

- Cyberpunk dark UI
- Real-time metrics
- Threat intelligence panels
- Multi-tab analysis workspace
- ML confidence indicators
- Risk visualization
- Downloadable reports

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Web dashboard |
| Scikit-learn | Machine learning |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Joblib | Model persistence |
| YARA | Signature scanning |
| EMBER Dataset | Malware training dataset |

---
# 📸 Screenshots

## 🖥️ Main Dashboard

<img width="940" height="489" alt="image" src="https://github.com/user-attachments/assets/87afa6c1-fccd-4e63-a196-5f6518fe35d1" />


---

## 📤 File Upload Interface

<img width="940" height="408" alt="image" src="https://github.com/user-attachments/assets/6d262686-fe90-4e45-af8f-f53c4ba324f4" />


---

## 🔍 PE Header & String Analysis

<img width="940" height="411" alt="image" src="https://github.com/user-attachments/assets/665b8ac7-10a6-4aff-b50c-9a7a4cd79085" />


---

## Meta Information & Cryptographic Hashes

<img width="940" height="267" alt="image" src="https://github.com/user-attachments/assets/43e31b1c-ef36-4bff-b63f-e728232ac83a" />


---

## 🌐 IOC Extraction Results

<img width="940" height="413" alt="image" src="https://github.com/user-attachments/assets/933c1559-7e47-4ff1-8022-e8cf81424a71" />


---

## 🤖 AI Threat Classification

<img width="940" height="316" alt="image" src="https://github.com/user-attachments/assets/d6131fa5-a067-4c48-8df0-3184e02e3934" />


---

## 📄 Downloadable Threat Report

<img width="940" height="346" alt="image" src="https://github.com/user-attachments/assets/060cfd34-ffdf-41dd-84d4-228c96ef70eb" />

---

Author

Abeera Chudhry


