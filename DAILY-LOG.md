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
## Day 3 - 25 December 2026

### Tasks Completed
- Updated the Python Flask API with login authentication functionality.
- Configured the API Deployment to reference Kubernetes Secrets.
- Validated the Helm chart using helm lint.
- Successfully rendered the Kubernetes manifests using helm template.
- Verified the API, frontend, and Redis resource configurations.
- Reviewed the Redis NetworkPolicy requirement.
- Worked on restricting Redis access to API pods only.

### Commands Used
- helm lint ./bluemarble -f ./bluemarble/values-dev.yaml
- helm template bluemarble ./bluemarble -f ./bluemarble/values-dev.yaml
- kubectl get pods -n ingress-nginx
- kubectl get events -n ingress-nginx --sort-by=.lastTimestamp
- minikube image ls

### Issues Faced
- Encountered ImagePullBackOff while enabling the Minikube Ingress addon.
- Identified a TLS certificate verification error during image downloads.
- The Ingress admission pods could not start successfully.
- Redis NetworkPolicy was missing from the rendered Helm manifests.

### Debugging Performed
- Investigated Kubernetes pod events to identify the Ingress image pull failure.
- Verified that the required Ingress images were available inside Minikube.
- Confirmed that Helm lint passed with zero failed charts.
- Reviewed the missing NetworkPolicy configuration.

### Pending Tasks
- Verify the Redis NetworkPolicy template.
- Create the Bluemarble namespace.
- Create Redis and login Secrets.
- Deploy the application using Helm.
- Resolve the Ingress addon issue.
- Test the login page, API endpoints, and Redis connectivity.
- Capture screenshots for PROOF.md.

### Next Steps
- Complete NetworkPolicy validation.
- Create the namespace and Kubernetes Secrets.
- Deploy the Bluemarble application.
- Verify that the frontend, API, and Redis pods are running.
---

## Day 4 - 26 December 2026

### Tasks Completed
- Continued working on the Bluemarble capstone project.
- Verified the Kubernetes NetworkPolicy configuration.
- Created the Bluemarble namespace.
- Configured Kubernetes Secrets for Redis and login credentials.
- Deployed the Bluemarble application using Helm.
- Verified that the API, frontend, and Redis pods were running.
- Confirmed that both API replicas were available.
- Verified the Redis StatefulSet, Services, and NetworkPolicy.
- Successfully deployed the application after temporarily disabling Ingress.
- Confirmed that the Helm release status was deployed.

### Commands Used
- helm template
- helm lint
- helm upgrade --install
- helm status bluemarble -n bluemarble
- kubectl get pods -n bluemarble
- kubectl get svc -n bluemarble
- kubectl get networkpolicy -n bluemarble

### Issues Faced
- Helm installation failed because the NGINX Ingress admission webhook was unavailable.
- Kubernetes reported connection refused while validating the Ingress resource.

### Debugging Performed
- Investigated the Helm deployment failure.
- Identified the Ingress admission webhook as the deployment blocker.
- Temporarily excluded the Ingress template.
- Redeployed the application successfully.
- Verified that the application pods were running.

### Next Steps
- Test the application using port forwarding.
- Verify API connectivity and Redis visitor counting.
- Continue troubleshooting Ingress.
- Test the frontend webpage.

---

## Day 5 - 27 December 2026

### Tasks Completed
- Continued investigating the Minikube Ingress configuration.
- Reviewed the Ingress controller and admission webhook issues.
- Verified the frontend and API connectivity using Kubernetes port forwarding.
- Accessed the Bluemarble frontend webpage through localhost:8090.
- Verified that the login interface and required application fields were displayed.
- Configured NGINX to forward API requests to the Flask backend.
- Successfully tested the /api/visits endpoint.
- Confirmed that the API returned the welcome message, pod name, version, and visitor count.
- Verified that the Redis visitor counter was functioning.
- Reviewed the login endpoint and identified the remaining authentication issue.
- Worked on the configuration approach for displaying username and demo password values from Kubernetes ConfigMap and Secret.

### Commands Used
- kubectl get pods -n ingress-nginx
- kubectl get events -n ingress-nginx --sort-by=.lastTimestamp
- kubectl port-forward -n bluemarble svc/bluemarble-api 5000:5000
- kubectl port-forward -n bluemarble svc/bluemarble-frontend 8090:80
- curl http://localhost:8090/api/visits
- curl -X POST http://localhost:8090/api/login
- kubectl rollout restart deployment/bluemarble-frontend -n bluemarble

### Issues Faced
- Ingress controller configuration was not fully resolved.
- Port 8080 was already being used by Jenkins.
- The frontend initially displayed an API 404 error.
- The login endpoint returned HTTP 404.

### Debugging Performed
- Used Kubernetes port forwarding to access the application without Ingress.
- Changed the local frontend port from 8080 to 8090.
- Investigated the API 404 error.
- Updated NGINX routing to forward /api requests to Flask.
- Tested API connectivity using curl.
- Confirmed that /api/visits returned HTTP 200.
- Identified that the login endpoint required further implementation.

### Results
- Bluemarble frontend was accessible through localhost:8090.
- NGINX successfully communicated with the Flask API.
- The /api/visits endpoint returned the expected JSON response.
- Redis visitor counting worked successfully.
- Login authentication and automatic configuration updates remained pending.

### Next Steps
- Complete the login API functionality.
- Display username and demo password from ConfigMap and Secret.
- Verify automatic configuration updates.
- Resolve the Ingress controller issue.
- Test Redis persistence, Helm upgrades, rollbacks, and HPA scaling.

---
## Day 6 - 28 December 2026

### Tasks Completed
- Resolved the Ingress controller issue.
- Applied the Bluemarble Ingress using Helm upgrade.
- Added the bluemarble.local entry to the hosts file.
- Accessed the application at http://bluemarble.local.
- Verified successful login with correct credentials.
- Verified that a wrong username or password shows an error message.

### Commands Used
- kubectl get pods -n ingress-nginx
- kubectl get events -n ingress-nginx --sort-by=.lastTimestamp
- minikube image ls
- kubectl replace --force -f <job>.yaml
- kubectl set image deployment/ingress-nginx-controller controller=<image:tag> -n ingress-nginx
- kubectl rollout status deployment/ingress-nginx-controller -n ingress-nginx
- helm upgrade bluemarble ./bluemarble -n bluemarble -f ./bluemarble/values-dev.yaml
- minikube tunnel
- curl -i -H "Host: bluemarble.local" http://127.0.0.1/

### Issues Faced
- Ingress admission and controller pods failed with ImagePullBackOff.
- The webhook certificate Secret was initially missing.
- The browser showed a DNS error for bluemarble.local.
- The welcome message configuration was unavailable because the files were not mounted in the API pod.

### Debugging Performed
- Removed the SHA256 digest from the admission Jobs and controller image.
- Added the hosts file entry for name resolution.
- Checked the API pod paths and worked on the ConfigMap and Secret volume mounts.

### Next Steps
- Verify automatic updates for ConfigMap and Secret changes.
- Test health probes, NetworkPolicy, HPA and helm test.
- Test upgrade, rollback and Redis persistence.
- Complete PROOF.md, README.md and TROUBLESHOOTING.md.