# 🔒 SecureVault AI: Offline Biometric-Secured Document Analysis

**A Zero-Trust, Air-Gapped AI Workspace for Sensitive Data.**

![Project Status](https://img.shields.io/badge/Status-Completed-success)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Llama 3.2](https://img.shields.io/badge/AI-Llama%203.2-purple)

## 📌 Overview
SecureVault AI is a privacy-first document analysis tool designed for high-security environments. Unlike cloud-based solutions (e.g., ChatGPT), this system runs **100% offline** on local hardware. It features a custom **Multi-Factor Biometric Gate** that requires both **Face Verification** and a specific **Liveness Gesture (Victory Sign ✌️)** to unlock.

## 🚀 Key Features
- **🔐 Biometric Security Gate:** Combines Facial Recognition (DeepFace) with Gesture Detection (MediaPipe) for anti-spoofing access control.
- **🧠 Local Intelligence:** Powered by **Meta Llama 3.2 (1B)** via **Ollama**, ensuring no data ever leaves the device.
- **📂 Secure Dashboard:** A dark-mode, hacker-style UI built with **Streamlit** for analyzing PDFs securely.
- **⚡ Performance:** Optimized for standard CPUs (Edge AI).

## 🛠️ Tech Stack
- **Language:** Python 3.11
- **Computer Vision:** OpenCV, MediaPipe, DeepFace (VGG-Face)
- **Generative AI:** Ollama, Llama 3.2:1b
- **Interface:** Streamlit

## ⚙️ Installation

1. **Clone the Repo**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/SecureVault-AI.git](https://github.com/YOUR_USERNAME/SecureVault-AI.git)
   cd SecureVault-AI