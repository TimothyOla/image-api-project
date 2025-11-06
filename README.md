# 🐳 Image API Project (Flask + Nginx + Docker Compose)

This project demonstrates how to build a simple **Flask API** and serve it through **Nginx** using **Docker Compose**.  
It includes two containers:
 (`img-api`)
 (`img-nginx`)

---

## 🚀 Project Overview

The Flask API runs inside a Python container and exposes endpoints on port **3020**.  
Nginx acts as a **reverse proxy**, forwarding requests from port **3060** on your machine to the Flask API.

It also serves static image files shared between both containers using a **Docker volume**.


