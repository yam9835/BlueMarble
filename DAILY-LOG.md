# Bluemarble Capstone Project - Daily Progress Log

## Day 1 - 23 December 2026

### Tasks Completed
- Reviewed and understood the Bluemarble capstone project requirements.
- Studied the three-tier architecture involving frontend, API, and Redis.
- Understood the requirements for Docker, Kubernetes, Helm, ConfigMaps, Secrets, Ingress, HPA, and NetworkPolicy.
- Reviewed the requirements for displaying configuration values on the HTML page.
- Planned the project structure and implementation approach.
- Checked the required installations and tools on the local laptop.

### Issues Faced
- No major issues reported.

### Next Steps
- Create the project directory and required files.
- Set up the umbrella Helm chart structure.
- Start developing the API and frontend.

---

## Day 2 - 24 December 2026

### Tasks Completed
- Created the CapstoneProject directory.
- Created separate folders for the API and frontend.
- Created the umbrella Helm chart named bluemarble.
- Created three Helm subcharts: frontend, api, and redis.
- Created Chart.yaml and values.yaml files.
- Created values-dev.yaml and values-prod.yaml for environment configurations.
- Created API files: app.py, requirements.txt, and Dockerfile.
- Created frontend files: index.html, nginx.conf, and Dockerfile.
- Created README.md, PROOF.md, TROUBLESHOOTING.md, and DAILY-LOG.md.
- Verified the project folder structure using the find command.

### Commands Used
- mkdir
- touch
- find . -type f

### Issues Faced
- No issues reported while creating the project structure.

### Next Steps
- Implement the Python Flask API.
- Configure Redis connectivity.
- Implement /health, /ready, and /api/visits endpoints.
- Build the API Docker image using Minikube.
- Start developing the frontend HTML page.

---