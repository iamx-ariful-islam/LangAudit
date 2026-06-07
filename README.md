# 🛡️ LangAudit

[![Python Version](https://img.shields.io/badge/Python-3.10+-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey)](https://github.com)
[![Static Analysis](https://img.shields.io/badge/Analysis-Static-red)](https://github.com/iamx-ariful-islam/LangAudit)
[![Security Scanner](https://img.shields.io/badge/Security-Scanner-orange)](https://github.com/iamx-ariful-islam/LangAudit)
[![Multi Language](https://img.shields.io/badge/Languages-15+-success)](https://github.com/iamx-ariful-islam/LangAudit)
[![Threaded Engine](https://img.shields.io/badge/Engine-Multi--Threaded-blueviolet)](https://github.com/iamx-ariful-islam/LangAudit)

**LangAudit** is a high-speed, multi-threaded, static polyglot code auditing framework designed for security researchers, developers, and penetration testers. It scans source code repositories for dangerous functions, insecure configurations, hardcoded secrets, and injection vectors across **15 different programming languages and frameworks**.

---


## ✨ Features

- ⚡ **Multi-Threaded Architecture:** Fully concurrent file processing queue for ultra-fast scans.
- 🎯 **15-Language Coverage:** Python, React, PHP, Node.js, Bash, Java, Go, C/C++, DevOps (Docker/K8s/Terraform), Ruby, Rust, C#, Swift, Kotlin, and SQL.
- 📂 **Modular Signatures:** Detection patterns are fully detached into an external `signatures.json` file for easy rule customization.
- 🤖 **Dual-Mode Execution:** Interactive configuration wizard for beginners and a robust CLI arguments bypass mode for automation/CI-CD pipelines.
- 🎨 **Visual Highlights:** Contextual terminal coloring that highlights the exact vulnerable function in the code line.

---


## 🚀 Installation

### Prerequisites
Make sure you have **Python 3.10+** and `pip` installed on your system.

### Automated Setup
You can install all dependencies instantly using our automated installer:

```bash
# Clone the repository
git clone https://github.com/iamx-ariful-islam/LangAudit.git
cd LangAudit

# Run the setup script (Linux/macOS)
chmod +x setup.sh
./setup.sh
```


## 🛠️ Usage

LangAudit can be run in two different modes:

### Mode 1: Interactive Wizard (Recommended for Manual Scans)
Simply execute the main script without any arguments to launch the step-by-step interactive setup wizard:

```bash
python LangAudit.py
```

### Mode 2: Direct CLI Override (Best for Automation & Scripting)
Bypass the interface menus entirely by passing arguments directly into the terminal execution path:

```bash
python LangAudit.py -t <threads> -l <language> -d <target_directory>
# or
python LangAudit.py -l <language> -d <target_directory/single_file_name>

```

#### Example Commands:

```bash
# Scan a Python project with 8 parallel worker threads
python LangAudit.py -t 8 -l python -d /path/to/my/python-app

# Audit Kubernetes & Docker infrastructure files
python LangAudit.py -t 4 -l devops -d /path/to/devops-configs
```


## 🗂️ Project Structure

```text
LangAudit/
├── vuln_files/           # Folder contains vulnerable files
├── screenshots/          # Folder contains demo screenshots or project images
├── LangAudit.py          # The multi-threaded polyglot auditing core engine
├── signatures.json       # External signature dictionary (15 language rulesets)
├── requirements.txt      # Python package prerequisites configuration
├── setup.sh              # Linux/macOS automated installation script
└── README.md             # Framework documentation profile (This file)
```


## Notes

The `requirements.txt` file, lists of all the Python libraries that my "**_Language Auditor_**" depends on and installs those packages from the file:

```bash
pip install -r requirements.txt
# or
sudo pip install -r requirements.txt
```


## Sreenshots

Here are some screenshots of the `Language Auditor` project:

**Manual Window**<br/>
![Manual Window](screenshots/main_1.png)<br/>
**Command Line Window**<br/>
![Command Line Window](screenshots/main_2.png)<br/>
**Vulnerability Output**<br/>
![Receive Data](screenshots/output.png)<br/>


## 🤝 Contributing

Contributions are welcome! If you want to add support for more languages or expand the security detection rulesets, please feel free to update `signatures.json`, open an issue, or submit a pull request.

---


## 🌐 For more or connect with me

<p align='center'>
  <a href="https://github.com/iamx-ariful-islam"><img src="https://img.shields.io/badge/GitHub-iamx--ariful--islam-black?style=for-the-badge&logo=github" /></a>&nbsp;&nbsp;
  <a href="https://bd.linkedin.com/in/iamx-ariful-islam"><img src="https://img.shields.io/badge/LinkedIn-Md.%20Ariful%20Islam-blue?style=for-the-badge&logo=linkedin" /></a>&nbsp;&nbsp;
  <a href="https://x.com/mx_ariful_islam"><img src="https://img.shields.io/badge/X-Md.%20Ariful%20Islam-black?style=for-the-badge&logo=x&logoColor=white" /></a>&nbsp;&nbsp;
  <a href="https://www.facebook.com/iamx.ariful.islam/"><img src="https://img.shields.io/badge/Facebook-MD.%20Ariful%20Islam-%231877F2.svg?style=for-the-badge&logo=facebook&logoColor=white" /></a>
</p>


## 📜 License

The [MIT](https://choosealicense.com/licenses/mit/) License (MIT)


## 💖 Thank You for Visiting!

> "Writing clean code is good, but ensuring it is secure and audited is significant."  
> — *Md. Ariful Islam*

Thank you for exploring this Language Audit tool. If this scanner helped you find vulnerabilities or optimized your development workflow, please consider giving it a ⭐!