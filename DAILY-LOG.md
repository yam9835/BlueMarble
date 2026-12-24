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
- Created the Bluemarble umbrella Helm chart.
- Created three Helm subcharts: frontend, api, and redis.
- Created Chart.yaml and values.yaml files for the umbrella chart and subcharts.
- Configured values-dev.yaml and values-prod.yaml with different replicas, resource limits, log levels, and welcome messages.
- Created the Python Flask API files: app.py, requirements.txt, and Dockerfile.
- Worked on the API endpoints: /health, /ready, and /api/visits.
- Configured the API to use Redis for visitor counting.
- Developed the frontend index.html with a login interface.
- Added username and password input fields and a login button.
- Added a login success message to be displayed after successful authentication.
- Included the mentor-required welcome message, pod name, application version, and visitor count below the login form.
- Added JavaScript to retrieve application information from /api/visits.
- Created the frontend Dockerfile and NGINX configuration.
- Built the API and frontend Docker images using Minikube.
- Created Kubernetes templates for frontend, API, and Redis subcharts.
- Added templates for Deployments, Services, ConfigMap, HPA, Ingress, StatefulSet, and NetworkPolicy.
- Configured Redis persistence using a PersistentVolumeClaim.
- Added API liveness and readiness probe configurations.
- Added Helm helper templates for resource names and labels.
- Worked on Git version control for saving daily project changes.
- Started Minikube and initiated the Ingress addon setup.
- Created README.md, PROOF.md, TROUBLESHOOTING.md, and DAILY-LOG.md.
- Verified the project structure using the find command.

### Commands Used
- mkdir
- touch
- find . -type f
- minikube start
- minikube status
- minikube image build
- minikube image ls
- minikube addons enable ingress
- git status
- helm dependency update
- helm lint
- helm template

### Issues Faced
- Python was not detected on the local Windows system.
- Initially attempted to build the API Docker image before starting Minikube.
- The Ingress addon required additional time during verification.
- Encountered a timeout while enabling the Minikube Ingress addon.
- The Ingress controller pods did not become ready within the expected time.

### Debugging and Learning
- Understood that Python does not need to be installed locally when using a Python-based Docker image.
- Identified that Minikube must be running before building images inside its container runtime.
- Learned how Helm values files control environment-specific application configurations.
- Understood how ConfigMaps and Secrets provide application configuration.
- Learned how Kubernetes readiness and liveness probes monitor application health.
- Reviewed debugging commands for checking Kubernetes pods, logs, and events.
- Investigated the Ingress addon timeout using Kubernetes pod status,
  descriptions, and events.

### Pending Verification
- Confirm that the Ingress addon is fully enabled.
- Validate the Helm templates using helm lint and helm template.
- Deploy the complete application to Minikube.
- Implement and test the /api/login endpoint.
- Verify Redis connectivity and visitor counter persistence.
- Test automatic ConfigMap and Secret updates.

### Next Steps
- Complete Ingress addon verification.
- Enable metrics-server.
- Validate the Helm chart.
- Create and configure the Redis Secret.
- Deploy the Bluemarble application using Helm.
- Test the frontend, API, and Redis connectivity.
- Implement login authentication and verify the success message.
- Capture deployment screenshots for PROOF.md.

---