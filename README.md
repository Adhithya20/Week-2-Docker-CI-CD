# Week 2 – Docker & CI/CD

## Project Overview
A Flask web application integrated with PostgreSQL, containerized using Docker and Docker Compose, with an automated CI/CD pipeline using GitHub Actions.

## Technologies Used
- Python Flask
- PostgreSQL
- Docker
- Docker Compose
- GitHub Actions
- Docker Hub
- Git and GitHub

## Features
- Flask REST API
- PostgreSQL database integration
- Multi-stage Dockerfile
- Docker Compose configuration
- Automated linting and testing
- Docker image build and push through GitHub Actions
- Commit SHA-based image tagging
- GitHub Secrets for credentials

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Adhithya20/Week-2-Docker-CI-CD.git
cd Week-2-Docker-CI-CD
```

Build and start the application:

```bash
docker compose up --build
```

Stop the application:

```bash
docker compose down
```

## CI/CD Workflow

GitHub Actions automatically runs on pushes and pull requests:

1. Lint
2. Run tests
3. Build Docker image
4. Push Docker image to Docker Hub

Credentials are stored securely using GitHub Secrets.

## Project Structure

```text
week2-docker-cicd/
├── app/
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── README.md
```

## Author
Adhithya P S