#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

# ============================================================
# NEW MODULE: Kubernetes & Docker
# ============================================================
kubernetes_module = {
    "id": "kubernetes-docker",
    "category": "Kubernetes & Docker",
    "topics": [
        {
            "title": "Docker Fundamentals",
            "content": [
                {
                    "type": "text",
                    "value": "Docker is a platform for developing, shipping, and running applications in containers. Containers package code and dependencies together, ensuring consistent behavior across environments."
                },
                {
                    "type": "text",
                    "value": "Docker vs Virtual Machines:"
                },
                {
                    "type": "table",
                    "headers": ["Aspect", "Docker Container", "Virtual Machine"],
                    "rows": [
                        ["Size", "MBs (lightweight)", "GBs (full OS)"],
                        ["Startup", "Seconds", "Minutes"],
                        ["Isolation", "Process-level", "Full OS isolation"],
                        ["OS", "Shares host kernel", "Own OS kernel"],
                        ["Resource Usage", "Low", "High"],
                        ["Portability", "Very high", "Limited"]
                    ]
                },
                {
                    "type": "text",
                    "value": "Docker Architecture:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "┌─────────────────────────────────────────────────────────────┐\n│                      Docker Client                           │\n│                   (docker build, run, pull)                  │\n└─────────────────────────┬───────────────────────────────────┘\n                          │ REST API\n                          ▼\n┌─────────────────────────────────────────────────────────────┐\n│                      Docker Daemon                           │\n│                      (dockerd)                               │\n├─────────────────────────────────────────────────────────────┤\n│  ┌───────────┐  ┌───────────┐  ┌───────────┐               │\n│  │ Container │  │ Container │  │ Container │               │\n│  │   App 1   │  │   App 2   │  │   App 3   │               │\n│  └───────────┘  └───────────┘  └───────────┘               │\n├─────────────────────────────────────────────────────────────┤\n│                    Docker Images                             │\n│              (Read-only templates)                           │\n├─────────────────────────────────────────────────────────────┤\n│                    Host Operating System                     │\n└─────────────────────────────────────────────────────────────┘"
                },
                {
                    "type": "text",
                    "value": "Dockerfile for Spring Boot Application:"
                },
                {
                    "type": "code",
                    "language": "dockerfile",
                    "value": "# Multi-stage build for smaller image\n\n# Stage 1: Build\nFROM maven:3.8-openjdk-17 AS builder\nWORKDIR /app\nCOPY pom.xml .\nRUN mvn dependency:go-offline  # Cache dependencies\nCOPY src ./src\nRUN mvn clean package -DskipTests\n\n# Stage 2: Run\nFROM openjdk:17-jdk-slim\nWORKDIR /app\n\n# Create non-root user for security\nRUN addgroup --system spring && adduser --system spring --ingroup spring\nUSER spring:spring\n\n# Copy JAR from builder stage\nCOPY --from=builder /app/target/*.jar app.jar\n\n# Expose port\nEXPOSE 8080\n\n# Health check\nHEALTHCHECK --interval=30s --timeout=3s \\\n  CMD curl -f http://localhost:8080/actuator/health || exit 1\n\n# Run application\nENTRYPOINT [\"java\", \"-jar\", \"app.jar\"]"
                },
                {
                    "type": "text",
                    "value": "Essential Docker Commands:"
                },
                {
                    "type": "code",
                    "language": "bash",
                    "value": "# Build image\ndocker build -t myapp:1.0 .\n\n# Run container\ndocker run -d -p 8080:8080 --name myapp myapp:1.0\n\n# Run with environment variables\ndocker run -d -p 8080:8080 \\\n  -e SPRING_PROFILES_ACTIVE=prod \\\n  -e DB_HOST=mysql \\\n  myapp:1.0\n\n# View running containers\ndocker ps\n\n# View logs\ndocker logs -f myapp\n\n# Execute command in container\ndocker exec -it myapp /bin/sh\n\n# Stop and remove\ndocker stop myapp\ndocker rm myapp\n\n# Push to registry\ndocker tag myapp:1.0 myregistry.com/myapp:1.0\ndocker push myregistry.com/myapp:1.0\n\n# Clean up\ndocker system prune -a  # Remove unused images, containers"
                },
                {
                    "type": "text",
                    "value": "Docker Compose for Multi-Container Setup:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# docker-compose.yml\nversion: '3.8'\n\nservices:\n  app:\n    build: .\n    ports:\n      - \"8080:8080\"\n    environment:\n      - SPRING_PROFILES_ACTIVE=docker\n      - DB_HOST=mysql\n      - REDIS_HOST=redis\n    depends_on:\n      - mysql\n      - redis\n    networks:\n      - app-network\n\n  mysql:\n    image: mysql:8.0\n    environment:\n      MYSQL_ROOT_PASSWORD: root\n      MYSQL_DATABASE: myapp\n    volumes:\n      - mysql-data:/var/lib/mysql\n    networks:\n      - app-network\n\n  redis:\n    image: redis:7-alpine\n    networks:\n      - app-network\n\nnetworks:\n  app-network:\n    driver: bridge\n\nvolumes:\n  mysql-data:"
                }
            ]
        },
        {
            "title": "Kubernetes Architecture & Core Concepts",
            "content": [
                {
                    "type": "text",
                    "value": "Kubernetes (K8s) is an open-source container orchestration platform that automates deployment, scaling, and management of containerized applications."
                },
                {
                    "type": "text",
                    "value": "Kubernetes Architecture:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "┌─────────────────────────────────────────────────────────────────────┐\n│                        KUBERNETES CLUSTER                            │\n├─────────────────────────────────────────────────────────────────────┤\n│                                                                      │\n│  ┌─────────────────── CONTROL PLANE (Master) ───────────────────┐   │\n│  │                                                               │   │\n│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │   │\n│  │  │ API Server  │  │  Scheduler  │  │ Controller Manager  │   │   │\n│  │  │ (kube-api)  │  │             │  │                     │   │   │\n│  │  └─────────────┘  └─────────────┘  └─────────────────────┘   │   │\n│  │                                                               │   │\n│  │  ┌─────────────────────────────────────────────────────────┐ │   │\n│  │  │                        etcd                              │ │   │\n│  │  │              (Key-Value Store for cluster state)         │ │   │\n│  │  └─────────────────────────────────────────────────────────┘ │   │\n│  └───────────────────────────────────────────────────────────────┘   │\n│                                                                      │\n│  ┌─────────────────── WORKER NODES ─────────────────────────────┐   │\n│  │                                                               │   │\n│  │  ┌─────────── Node 1 ───────────┐  ┌─────── Node 2 ────────┐ │   │\n│  │  │ ┌───────┐ ┌───────┐ ┌──────┐ │  │ ┌───────┐ ┌───────┐  │ │   │\n│  │  │ │ Pod 1 │ │ Pod 2 │ │Pod 3 │ │  │ │ Pod 4 │ │ Pod 5 │  │ │   │\n│  │  │ └───────┘ └───────┘ └──────┘ │  │ └───────┘ └───────┘  │ │   │\n│  │  │                              │  │                       │ │   │\n│  │  │ ┌──────────────────────────┐ │  │ ┌───────────────────┐ │ │   │\n│  │  │ │        kubelet           │ │  │ │      kubelet      │ │ │   │\n│  │  │ │     (Node Agent)         │ │  │ │                   │ │ │   │\n│  │  │ └──────────────────────────┘ │  │ └───────────────────┘ │ │   │\n│  │  │ ┌──────────────────────────┐ │  │ ┌───────────────────┐ │ │   │\n│  │  │ │      kube-proxy          │ │  │ │    kube-proxy     │ │ │   │\n│  │  │ │   (Network Proxy)        │ │  │ │                   │ │ │   │\n│  │  │ └──────────────────────────┘ │  │ └───────────────────┘ │ │   │\n│  │  │ ┌──────────────────────────┐ │  │ ┌───────────────────┐ │ │   │\n│  │  │ │   Container Runtime      │ │  │ │ Container Runtime │ │ │   │\n│  │  │ │   (Docker/containerd)    │ │  │ │                   │ │ │   │\n│  │  │ └──────────────────────────┘ │  │ └───────────────────┘ │ │   │\n│  │  └──────────────────────────────┘  └───────────────────────┘ │   │\n│  └───────────────────────────────────────────────────────────────┘   │\n└─────────────────────────────────────────────────────────────────────┘"
                },
                {
                    "type": "text",
                    "value": "Control Plane Components:"
                },
                {
                    "type": "table",
                    "headers": ["Component", "Purpose"],
                    "rows": [
                        ["API Server", "Frontend for K8s control plane. All communications go through it"],
                        ["etcd", "Distributed key-value store for all cluster data"],
                        ["Scheduler", "Assigns pods to nodes based on resources, constraints"],
                        ["Controller Manager", "Runs controllers (Deployment, ReplicaSet, Node, etc.)"],
                        ["Cloud Controller", "Interacts with cloud provider APIs (optional)"]
                    ]
                },
                {
                    "type": "text",
                    "value": "Worker Node Components:"
                },
                {
                    "type": "table",
                    "headers": ["Component", "Purpose"],
                    "rows": [
                        ["kubelet", "Agent that ensures containers are running in pods"],
                        ["kube-proxy", "Network proxy, maintains network rules on nodes"],
                        ["Container Runtime", "Software to run containers (Docker, containerd, CRI-O)"]
                    ]
                },
                {
                    "type": "text",
                    "value": "How Docker Image becomes K8s Cluster:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "Developer's Machine          Container Registry         Kubernetes Cluster\n─────────────────────        ──────────────────         ──────────────────\n\n┌─────────────┐              ┌─────────────┐            ┌─────────────────┐\n│ Dockerfile  │              │   Docker    │            │   K8s pulls     │\n│     +       │  docker push │   Hub /     │  kubectl   │   image and     │\n│ Source Code │ ──────────→  │   ECR /     │  apply  →  │   creates Pods  │\n│     ↓       │              │   GCR       │            │                 │\n│ docker build│              └─────────────┘            │ ┌─────┐ ┌─────┐ │\n│     ↓       │                                         │ │ Pod │ │ Pod │ │\n│ Docker Image│                                         │ └─────┘ └─────┘ │\n└─────────────┘                                         └─────────────────┘\n\nFlow:\n1. Write Dockerfile + application code\n2. Build Docker image: docker build -t myapp:1.0 .\n3. Push to registry: docker push registry.com/myapp:1.0\n4. Create K8s manifest (deployment.yaml) referencing image\n5. Apply to cluster: kubectl apply -f deployment.yaml\n6. K8s pulls image from registry and creates pods"
                }
            ]
        },
        {
            "title": "Pods, Deployments & ReplicaSets",
            "content": [
                {
                    "type": "text",
                    "value": "Pod is the smallest deployable unit in Kubernetes. It can contain one or more containers that share storage and network."
                },
                {
                    "type": "text",
                    "value": "Pod YAML:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# pod.yaml - Basic pod definition\napiVersion: v1\nkind: Pod\nmetadata:\n  name: myapp-pod\n  labels:\n    app: myapp\n    tier: backend\nspec:\n  containers:\n  - name: myapp\n    image: myregistry.com/myapp:1.0\n    ports:\n    - containerPort: 8080\n    resources:\n      requests:\n        memory: \"256Mi\"\n        cpu: \"250m\"\n      limits:\n        memory: \"512Mi\"\n        cpu: \"500m\"\n    env:\n    - name: SPRING_PROFILES_ACTIVE\n      value: \"prod\"\n    - name: DB_PASSWORD\n      valueFrom:\n        secretKeyRef:\n          name: db-secret\n          key: password\n    livenessProbe:\n      httpGet:\n        path: /actuator/health/liveness\n        port: 8080\n      initialDelaySeconds: 30\n      periodSeconds: 10\n    readinessProbe:\n      httpGet:\n        path: /actuator/health/readiness\n        port: 8080\n      initialDelaySeconds: 5\n      periodSeconds: 5"
                },
                {
                    "type": "text",
                    "value": "Deployment - Manages ReplicaSets and provides declarative updates:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# deployment.yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: myapp-deployment\n  labels:\n    app: myapp\nspec:\n  replicas: 3                    # Number of pod replicas\n  selector:\n    matchLabels:\n      app: myapp                 # Must match pod labels\n  strategy:\n    type: RollingUpdate          # or Recreate\n    rollingUpdate:\n      maxSurge: 1                # Max pods above desired during update\n      maxUnavailable: 0          # Max pods unavailable during update\n  template:                      # Pod template\n    metadata:\n      labels:\n        app: myapp\n    spec:\n      containers:\n      - name: myapp\n        image: myregistry.com/myapp:1.0\n        ports:\n        - containerPort: 8080\n        resources:\n          requests:\n            memory: \"256Mi\"\n            cpu: \"250m\"\n          limits:\n            memory: \"512Mi\"\n            cpu: \"500m\"\n        envFrom:\n        - configMapRef:\n            name: myapp-config\n        - secretRef:\n            name: myapp-secrets"
                },
                {
                    "type": "text",
                    "value": "Deployment → ReplicaSet → Pods Relationship:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "┌─────────────────────────────────────────────────────────────┐\n│                      Deployment                              │\n│                    (myapp-deployment)                        │\n│                                                              │\n│  Manages versioned ReplicaSets for rolling updates           │\n│                                                              │\n│  ┌─────────────────────────────────────────────────────────┐ │\n│  │                    ReplicaSet                           │ │\n│  │              (myapp-deployment-abc123)                  │ │\n│  │                                                         │ │\n│  │   Ensures desired number of pod replicas running        │ │\n│  │                                                         │ │\n│  │   ┌─────────┐   ┌─────────┐   ┌─────────┐              │ │\n│  │   │  Pod 1  │   │  Pod 2  │   │  Pod 3  │              │ │\n│  │   │ myapp   │   │ myapp   │   │ myapp   │              │ │\n│  │   └─────────┘   └─────────┘   └─────────┘              │ │\n│  │                                                         │ │\n│  └─────────────────────────────────────────────────────────┘ │\n└─────────────────────────────────────────────────────────────┘\n\nDuring Rolling Update:\n- New ReplicaSet created with new image version\n- Pods gradually shifted from old to new ReplicaSet\n- Old ReplicaSet scaled down to 0 (kept for rollback)"
                },
                {
                    "type": "text",
                    "value": "Common kubectl Commands:"
                },
                {
                    "type": "code",
                    "language": "bash",
                    "value": "# Apply deployment\nkubectl apply -f deployment.yaml\n\n# View deployments\nkubectl get deployments\nkubectl describe deployment myapp-deployment\n\n# View pods\nkubectl get pods\nkubectl get pods -l app=myapp  # Filter by label\nkubectl describe pod myapp-pod-xyz\n\n# View logs\nkubectl logs myapp-pod-xyz\nkubectl logs -f myapp-pod-xyz  # Follow logs\nkubectl logs myapp-pod-xyz -c container-name  # Specific container\n\n# Execute in pod\nkubectl exec -it myapp-pod-xyz -- /bin/sh\n\n# Scale deployment\nkubectl scale deployment myapp-deployment --replicas=5\n\n# Update image (rolling update)\nkubectl set image deployment/myapp-deployment myapp=myregistry.com/myapp:2.0\n\n# Rollback\nkubectl rollout undo deployment/myapp-deployment\nkubectl rollout history deployment/myapp-deployment\n\n# Delete\nkubectl delete deployment myapp-deployment"
                }
            ]
        },
        {
            "title": "Services & Networking",
            "content": [
                {
                    "type": "text",
                    "value": "Service is an abstraction that defines a logical set of Pods and a policy to access them. It provides stable networking for pods (which have dynamic IPs)."
                },
                {
                    "type": "text",
                    "value": "Service Types:"
                },
                {
                    "type": "table",
                    "headers": ["Type", "Description", "Use Case"],
                    "rows": [
                        ["ClusterIP", "Internal IP, only accessible within cluster", "Internal services, databases"],
                        ["NodePort", "Exposes on each node's IP at static port", "Development, testing"],
                        ["LoadBalancer", "Exposes externally using cloud load balancer", "Production external access"],
                        ["ExternalName", "Maps to external DNS name", "External services integration"]
                    ]
                },
                {
                    "type": "text",
                    "value": "ClusterIP Service (Default):"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# service-clusterip.yaml\napiVersion: v1\nkind: Service\nmetadata:\n  name: myapp-service\nspec:\n  type: ClusterIP           # Default type\n  selector:\n    app: myapp              # Selects pods with this label\n  ports:\n  - port: 80                # Service port\n    targetPort: 8080        # Container port\n    protocol: TCP\n\n# Access within cluster:\n# http://myapp-service:80\n# http://myapp-service.default.svc.cluster.local:80"
                },
                {
                    "type": "text",
                    "value": "NodePort Service:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# service-nodeport.yaml\napiVersion: v1\nkind: Service\nmetadata:\n  name: myapp-nodeport\nspec:\n  type: NodePort\n  selector:\n    app: myapp\n  ports:\n  - port: 80\n    targetPort: 8080\n    nodePort: 30080         # Port on each node (30000-32767)\n\n# Access: http://<any-node-ip>:30080"
                },
                {
                    "type": "text",
                    "value": "LoadBalancer Service:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# service-loadbalancer.yaml\napiVersion: v1\nkind: Service\nmetadata:\n  name: myapp-lb\n  annotations:\n    # AWS-specific annotations\n    service.beta.kubernetes.io/aws-load-balancer-type: nlb\nspec:\n  type: LoadBalancer\n  selector:\n    app: myapp\n  ports:\n  - port: 80\n    targetPort: 8080\n\n# Cloud provider creates external load balancer\n# Access: http://<external-lb-ip>:80"
                },
                {
                    "type": "text",
                    "value": "Service Discovery & DNS:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "DNS Resolution in Kubernetes:\n\n┌──────────────────────────────────────────────────────────────┐\n│ Service: myapp-service                                        │\n│ Namespace: production                                         │\n│                                                               │\n│ DNS Names:                                                    │\n│ • myapp-service                    (same namespace)          │\n│ • myapp-service.production         (cross namespace)         │\n│ • myapp-service.production.svc     (explicit)                │\n│ • myapp-service.production.svc.cluster.local (FQDN)          │\n└──────────────────────────────────────────────────────────────┘\n\nIn Spring Boot application.yml:\n\nspring:\n  datasource:\n    url: jdbc:mysql://mysql-service:3306/mydb  # Service name as host\n  redis:\n    host: redis-service                         # Another service"
                }
            ]
        },
        {
            "title": "Ingress & Ingress Controller",
            "content": [
                {
                    "type": "text",
                    "value": "Ingress exposes HTTP/HTTPS routes from outside the cluster to services within the cluster. It provides load balancing, SSL termination, and name-based virtual hosting."
                },
                {
                    "type": "text",
                    "value": "Ingress Architecture:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "                    Internet\n                        │\n                        ▼\n              ┌─────────────────┐\n              │  Load Balancer  │\n              │  (Cloud/Metal)  │\n              └────────┬────────┘\n                       │\n                       ▼\n              ┌─────────────────┐\n              │    Ingress      │  ← Ingress Controller (Nginx, Traefik, etc.)\n              │   Controller    │\n              └────────┬────────┘\n                       │\n         ┌─────────────┼─────────────┐\n         │             │             │\n         ▼             ▼             ▼\n   ┌───────────┐ ┌───────────┐ ┌───────────┐\n   │  Service  │ │  Service  │ │  Service  │\n   │   /api    │ │   /web    │ │  /admin   │\n   └─────┬─────┘ └─────┬─────┘ └─────┬─────┘\n         │             │             │\n         ▼             ▼             ▼\n      [Pods]        [Pods]        [Pods]"
                },
                {
                    "type": "text",
                    "value": "Basic Ingress with Path-Based Routing:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# ingress.yaml\napiVersion: networking.k8s.io/v1\nkind: Ingress\nmetadata:\n  name: myapp-ingress\n  annotations:\n    nginx.ingress.kubernetes.io/rewrite-target: /\n    nginx.ingress.kubernetes.io/ssl-redirect: \"true\"\nspec:\n  ingressClassName: nginx\n  rules:\n  - host: myapp.example.com\n    http:\n      paths:\n      - path: /api\n        pathType: Prefix\n        backend:\n          service:\n            name: api-service\n            port:\n              number: 80\n      - path: /\n        pathType: Prefix\n        backend:\n          service:\n            name: frontend-service\n            port:\n              number: 80"
                },
                {
                    "type": "text",
                    "value": "Ingress with TLS/SSL:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# ingress-tls.yaml\napiVersion: networking.k8s.io/v1\nkind: Ingress\nmetadata:\n  name: myapp-ingress-tls\n  annotations:\n    cert-manager.io/cluster-issuer: letsencrypt-prod\nspec:\n  ingressClassName: nginx\n  tls:\n  - hosts:\n    - myapp.example.com\n    secretName: myapp-tls-secret    # TLS certificate secret\n  rules:\n  - host: myapp.example.com\n    http:\n      paths:\n      - path: /\n        pathType: Prefix\n        backend:\n          service:\n            name: myapp-service\n            port:\n              number: 80\n\n---\n# Create TLS secret manually (or use cert-manager)\napiVersion: v1\nkind: Secret\nmetadata:\n  name: myapp-tls-secret\ntype: kubernetes.io/tls\ndata:\n  tls.crt: <base64-encoded-cert>\n  tls.key: <base64-encoded-key>"
                },
                {
                    "type": "text",
                    "value": "Host-Based Routing (Multiple Domains):"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# ingress-multi-host.yaml\napiVersion: networking.k8s.io/v1\nkind: Ingress\nmetadata:\n  name: multi-host-ingress\nspec:\n  ingressClassName: nginx\n  rules:\n  - host: api.mycompany.com\n    http:\n      paths:\n      - path: /\n        pathType: Prefix\n        backend:\n          service:\n            name: api-service\n            port:\n              number: 80\n  - host: app.mycompany.com\n    http:\n      paths:\n      - path: /\n        pathType: Prefix\n        backend:\n          service:\n            name: web-service\n            port:\n              number: 80\n  - host: admin.mycompany.com\n    http:\n      paths:\n      - path: /\n        pathType: Prefix\n        backend:\n          service:\n            name: admin-service\n            port:\n              number: 80"
                },
                {
                    "type": "text",
                    "value": "Common Ingress Annotations:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "metadata:\n  annotations:\n    # Rate limiting\n    nginx.ingress.kubernetes.io/limit-rps: \"10\"\n    \n    # Timeouts\n    nginx.ingress.kubernetes.io/proxy-connect-timeout: \"30\"\n    nginx.ingress.kubernetes.io/proxy-read-timeout: \"60\"\n    \n    # CORS\n    nginx.ingress.kubernetes.io/enable-cors: \"true\"\n    nginx.ingress.kubernetes.io/cors-allow-origin: \"*\"\n    \n    # Redirect HTTP to HTTPS\n    nginx.ingress.kubernetes.io/ssl-redirect: \"true\"\n    \n    # Sticky sessions\n    nginx.ingress.kubernetes.io/affinity: \"cookie\"\n    \n    # Whitelist IPs\n    nginx.ingress.kubernetes.io/whitelist-source-range: \"10.0.0.0/8\""
                }
            ]
        },
        {
            "title": "ConfigMaps & Secrets",
            "content": [
                {
                    "type": "text",
                    "value": "ConfigMaps store non-confidential configuration data. Secrets store sensitive data like passwords, tokens, and keys (base64 encoded)."
                },
                {
                    "type": "text",
                    "value": "ConfigMap:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# configmap.yaml\napiVersion: v1\nkind: ConfigMap\nmetadata:\n  name: myapp-config\ndata:\n  # Key-value pairs\n  SPRING_PROFILES_ACTIVE: \"prod\"\n  LOG_LEVEL: \"INFO\"\n  MAX_CONNECTIONS: \"100\"\n  \n  # File-like keys\n  application.properties: |\n    server.port=8080\n    spring.datasource.url=jdbc:mysql://mysql-service:3306/mydb\n    spring.redis.host=redis-service"
                },
                {
                    "type": "text",
                    "value": "Secret:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# secret.yaml\napiVersion: v1\nkind: Secret\nmetadata:\n  name: myapp-secrets\ntype: Opaque\ndata:\n  # Values must be base64 encoded\n  # echo -n 'mypassword' | base64\n  DB_PASSWORD: bXlwYXNzd29yZA==\n  API_KEY: c2VjcmV0a2V5MTIz\n\n---\n# Or use stringData (auto-encoded)\napiVersion: v1\nkind: Secret\nmetadata:\n  name: myapp-secrets-plain\ntype: Opaque\nstringData:\n  DB_PASSWORD: mypassword\n  API_KEY: secretkey123"
                },
                {
                    "type": "text",
                    "value": "Using ConfigMap and Secret in Pods:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# deployment-with-config.yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: myapp\nspec:\n  template:\n    spec:\n      containers:\n      - name: myapp\n        image: myapp:1.0\n        \n        # Method 1: Individual env vars\n        env:\n        - name: DB_PASSWORD\n          valueFrom:\n            secretKeyRef:\n              name: myapp-secrets\n              key: DB_PASSWORD\n        - name: LOG_LEVEL\n          valueFrom:\n            configMapKeyRef:\n              name: myapp-config\n              key: LOG_LEVEL\n        \n        # Method 2: All keys as env vars\n        envFrom:\n        - configMapRef:\n            name: myapp-config\n        - secretRef:\n            name: myapp-secrets\n        \n        # Method 3: Mount as files\n        volumeMounts:\n        - name: config-volume\n          mountPath: /app/config\n          readOnly: true\n        \n      volumes:\n      - name: config-volume\n        configMap:\n          name: myapp-config"
                },
                {
                    "type": "text",
                    "value": "Create from command line:"
                },
                {
                    "type": "code",
                    "language": "bash",
                    "value": "# Create ConfigMap from literal values\nkubectl create configmap myapp-config \\\n  --from-literal=LOG_LEVEL=INFO \\\n  --from-literal=MAX_CONNECTIONS=100\n\n# Create ConfigMap from file\nkubectl create configmap myapp-config \\\n  --from-file=application.properties\n\n# Create Secret from literal\nkubectl create secret generic myapp-secrets \\\n  --from-literal=DB_PASSWORD=mypassword\n\n# Create Secret from file\nkubectl create secret generic tls-secret \\\n  --from-file=tls.crt=server.crt \\\n  --from-file=tls.key=server.key"
                }
            ]
        },
        {
            "title": "HPA & VPA - Auto Scaling",
            "content": [
                {
                    "type": "text",
                    "value": "Horizontal Pod Autoscaler (HPA) automatically scales the number of pods. Vertical Pod Autoscaler (VPA) automatically adjusts CPU and memory requests/limits."
                },
                {
                    "type": "text",
                    "value": "HPA vs VPA:"
                },
                {
                    "type": "table",
                    "headers": ["Aspect", "HPA (Horizontal)", "VPA (Vertical)"],
                    "rows": [
                        ["Scales", "Number of pods", "Pod resources (CPU/Memory)"],
                        ["Direction", "Out/In (more/fewer pods)", "Up/Down (bigger/smaller pods)"],
                        ["Downtime", "No downtime", "Requires pod restart"],
                        ["Use Case", "Stateless apps, web servers", "Stateful apps, databases"],
                        ["Default", "Built into K8s", "Requires separate installation"]
                    ]
                },
                {
                    "type": "text",
                    "value": "Horizontal Pod Autoscaler (HPA):"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# hpa.yaml\napiVersion: autoscaling/v2\nkind: HorizontalPodAutoscaler\nmetadata:\n  name: myapp-hpa\nspec:\n  scaleTargetRef:\n    apiVersion: apps/v1\n    kind: Deployment\n    name: myapp-deployment\n  \n  minReplicas: 2              # Minimum pods\n  maxReplicas: 10             # Maximum pods\n  \n  metrics:\n  # Scale based on CPU\n  - type: Resource\n    resource:\n      name: cpu\n      target:\n        type: Utilization\n        averageUtilization: 70    # Target 70% CPU usage\n  \n  # Scale based on Memory\n  - type: Resource\n    resource:\n      name: memory\n      target:\n        type: Utilization\n        averageUtilization: 80    # Target 80% memory usage\n  \n  # Scale based on custom metric (e.g., requests per second)\n  - type: Pods\n    pods:\n      metric:\n        name: http_requests_per_second\n      target:\n        type: AverageValue\n        averageValue: \"1000\"\n  \n  behavior:\n    scaleDown:\n      stabilizationWindowSeconds: 300  # Wait 5 min before scaling down\n      policies:\n      - type: Percent\n        value: 10\n        periodSeconds: 60             # Scale down max 10% per minute\n    scaleUp:\n      stabilizationWindowSeconds: 0\n      policies:\n      - type: Percent\n        value: 100\n        periodSeconds: 15             # Can double pods every 15 sec"
                },
                {
                    "type": "text",
                    "value": "HPA Scaling Visualization:"
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "CPU Usage Over Time:\n\n100% ─────────────────────────────────────────\n 90% │                    ┌────┐\n 80% │                 ┌──┘    │\n 70% │─ ─ ─ ─ ─ ─ ─ ─ ─│─ ─ ─ ─│─ ─ ─ Target ─\n 60% │        ┌────────┘       │\n 50% │        │                └──────┐\n 40% │   ┌────┘                       │\n 30% │───┘                            └───────\n     └────────────────────────────────────────\n          Time →\n\nPods:  2    2    3    4    5    5    4    3    2\n           ↑              ↑              ↑\n        Scale Up      Peak Load      Scale Down\n        (CPU > 70%)                  (CPU < 70%)"
                },
                {
                    "type": "text",
                    "value": "Vertical Pod Autoscaler (VPA):"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# vpa.yaml\napiVersion: autoscaling.k8s.io/v1\nkind: VerticalPodAutoscaler\nmetadata:\n  name: myapp-vpa\nspec:\n  targetRef:\n    apiVersion: apps/v1\n    kind: Deployment\n    name: myapp-deployment\n  \n  updatePolicy:\n    updateMode: \"Auto\"        # Auto, Recreate, Initial, Off\n  \n  resourcePolicy:\n    containerPolicies:\n    - containerName: myapp\n      minAllowed:\n        cpu: \"100m\"\n        memory: \"128Mi\"\n      maxAllowed:\n        cpu: \"2\"\n        memory: \"4Gi\"\n      controlledResources: [\"cpu\", \"memory\"]\n      controlledValues: RequestsAndLimits"
                },
                {
                    "type": "text",
                    "value": "VPA Update Modes:"
                },
                {
                    "type": "list",
                    "items": [
                        "Off: VPA only provides recommendations, no auto-update",
                        "Initial: VPA only assigns resources at pod creation",
                        "Recreate: VPA evicts pods that need updates (causes downtime)",
                        "Auto: Currently same as Recreate, future in-place updates"
                    ]
                },
                {
                    "type": "text",
                    "value": "kubectl Commands for Autoscaling:"
                },
                {
                    "type": "code",
                    "language": "bash",
                    "value": "# Create HPA imperatively\nkubectl autoscale deployment myapp-deployment \\\n  --min=2 --max=10 --cpu-percent=70\n\n# View HPA status\nkubectl get hpa\nkubectl describe hpa myapp-hpa\n\n# View current metrics\nkubectl top pods\nkubectl top nodes\n\n# View VPA recommendations\nkubectl describe vpa myapp-vpa"
                },
                {
                    "type": "text",
                    "value": "Best Practices:"
                },
                {
                    "type": "list",
                    "items": [
                        "Always set resource requests/limits for HPA to work",
                        "Don't use HPA and VPA together on the same metric (CPU/memory)",
                        "Use HPA for stateless apps, VPA for stateful apps",
                        "Set appropriate stabilization windows to prevent thrashing",
                        "Monitor and tune based on actual usage patterns"
                    ]
                }
            ]
        },
        {
            "title": "Namespaces, Labels & Resource Quotas",
            "content": [
                {
                    "type": "text",
                    "value": "Namespaces provide logical isolation within a cluster. Labels are key-value pairs for organizing and selecting resources. Resource Quotas limit resource consumption per namespace."
                },
                {
                    "type": "text",
                    "value": "Namespaces:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# namespace.yaml\napiVersion: v1\nkind: Namespace\nmetadata:\n  name: production\n  labels:\n    env: production\n\n---\napiVersion: v1\nkind: Namespace\nmetadata:\n  name: staging\n  labels:\n    env: staging"
                },
                {
                    "type": "code",
                    "language": "bash",
                    "value": "# Create namespace\nkubectl create namespace production\n\n# List namespaces\nkubectl get namespaces\n\n# Set default namespace for context\nkubectl config set-context --current --namespace=production\n\n# Deploy to specific namespace\nkubectl apply -f deployment.yaml -n production\n\n# View resources in namespace\nkubectl get all -n production"
                },
                {
                    "type": "text",
                    "value": "Labels and Selectors:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# Labels on resources\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: myapp\n  labels:\n    app: myapp\n    tier: backend\n    env: production\n    version: v1.0.0\nspec:\n  selector:\n    matchLabels:\n      app: myapp          # Pods must have this label\n  template:\n    metadata:\n      labels:\n        app: myapp\n        tier: backend"
                },
                {
                    "type": "code",
                    "language": "bash",
                    "value": "# Query by labels\nkubectl get pods -l app=myapp\nkubectl get pods -l 'env in (production, staging)'\nkubectl get pods -l app=myapp,tier=backend\nkubectl get pods -l 'app!=frontend'\n\n# Add/update labels\nkubectl label pod myapp-pod version=v2.0.0\nkubectl label pod myapp-pod version=v2.0.0 --overwrite\n\n# Remove label\nkubectl label pod myapp-pod version-"
                },
                {
                    "type": "text",
                    "value": "Resource Quotas:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# resource-quota.yaml\napiVersion: v1\nkind: ResourceQuota\nmetadata:\n  name: production-quota\n  namespace: production\nspec:\n  hard:\n    # Compute resources\n    requests.cpu: \"10\"           # Total CPU requests\n    requests.memory: \"20Gi\"      # Total memory requests\n    limits.cpu: \"20\"             # Total CPU limits\n    limits.memory: \"40Gi\"        # Total memory limits\n    \n    # Object counts\n    pods: \"50\"                   # Max pods\n    services: \"10\"               # Max services\n    secrets: \"20\"                # Max secrets\n    configmaps: \"20\"             # Max configmaps\n    persistentvolumeclaims: \"10\" # Max PVCs"
                },
                {
                    "type": "text",
                    "value": "LimitRange (Default limits for pods):"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# limit-range.yaml\napiVersion: v1\nkind: LimitRange\nmetadata:\n  name: default-limits\n  namespace: production\nspec:\n  limits:\n  - type: Container\n    default:              # Default limits if not specified\n      cpu: \"500m\"\n      memory: \"512Mi\"\n    defaultRequest:       # Default requests if not specified\n      cpu: \"100m\"\n      memory: \"128Mi\"\n    min:                  # Minimum allowed\n      cpu: \"50m\"\n      memory: \"64Mi\"\n    max:                  # Maximum allowed\n      cpu: \"2\"\n      memory: \"4Gi\""
                }
            ]
        },
        {
            "title": "Persistent Volumes & Storage",
            "content": [
                {
                    "type": "text",
                    "value": "PersistentVolume (PV) is storage provisioned by admin. PersistentVolumeClaim (PVC) is a request for storage by a user. StorageClass enables dynamic provisioning."
                },
                {
                    "type": "code",
                    "language": "text",
                    "value": "Storage Flow:\n\n┌─────────────────┐         ┌─────────────────┐\n│  StorageClass   │         │ PersistentVolume│\n│ (Provisioner)   │         │     (PV)        │\n└────────┬────────┘         └────────┬────────┘\n         │                           │\n         │ Dynamic                   │ Static\n         │ Provisioning              │ Provisioning\n         │                           │\n         └───────────┬───────────────┘\n                     │\n                     ▼\n         ┌─────────────────────┐\n         │ PersistentVolumeClaim│\n         │        (PVC)         │\n         └──────────┬──────────┘\n                    │\n                    ▼\n         ┌─────────────────────┐\n         │        Pod          │\n         │  (mounts volume)    │\n         └─────────────────────┘"
                },
                {
                    "type": "text",
                    "value": "PersistentVolumeClaim:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# pvc.yaml\napiVersion: v1\nkind: PersistentVolumeClaim\nmetadata:\n  name: mysql-pvc\nspec:\n  accessModes:\n    - ReadWriteOnce          # RWO, ROX, RWX\n  storageClassName: standard  # Use StorageClass\n  resources:\n    requests:\n      storage: 10Gi\n\n---\n# Using PVC in Pod\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: mysql\nspec:\n  template:\n    spec:\n      containers:\n      - name: mysql\n        image: mysql:8.0\n        volumeMounts:\n        - name: mysql-storage\n          mountPath: /var/lib/mysql\n      volumes:\n      - name: mysql-storage\n        persistentVolumeClaim:\n          claimName: mysql-pvc"
                },
                {
                    "type": "text",
                    "value": "Access Modes:"
                },
                {
                    "type": "list",
                    "items": [
                        "ReadWriteOnce (RWO): Mounted read-write by single node",
                        "ReadOnlyMany (ROX): Mounted read-only by many nodes",
                        "ReadWriteMany (RWX): Mounted read-write by many nodes"
                    ]
                }
            ]
        },
        {
            "title": "Health Checks & Probes",
            "content": [
                {
                    "type": "text",
                    "value": "Kubernetes uses probes to check container health. There are three types: Liveness, Readiness, and Startup probes."
                },
                {
                    "type": "table",
                    "headers": ["Probe", "Purpose", "Action on Failure"],
                    "rows": [
                        ["Liveness", "Is container running?", "Restart container"],
                        ["Readiness", "Is container ready for traffic?", "Remove from Service endpoints"],
                        ["Startup", "Has container started?", "Kill container (slow starting apps)"]
                    ]
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# probes.yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: myapp\nspec:\n  template:\n    spec:\n      containers:\n      - name: myapp\n        image: myapp:1.0\n        ports:\n        - containerPort: 8080\n        \n        # Startup Probe - for slow starting apps\n        startupProbe:\n          httpGet:\n            path: /actuator/health\n            port: 8080\n          failureThreshold: 30      # Try 30 times\n          periodSeconds: 10         # Every 10 seconds (5 min total)\n        \n        # Liveness Probe - restart if unhealthy\n        livenessProbe:\n          httpGet:\n            path: /actuator/health/liveness\n            port: 8080\n          initialDelaySeconds: 0    # Start after startup probe succeeds\n          periodSeconds: 10\n          timeoutSeconds: 5\n          failureThreshold: 3       # Restart after 3 failures\n        \n        # Readiness Probe - remove from service if not ready\n        readinessProbe:\n          httpGet:\n            path: /actuator/health/readiness\n            port: 8080\n          initialDelaySeconds: 0\n          periodSeconds: 5\n          timeoutSeconds: 3\n          failureThreshold: 3"
                },
                {
                    "type": "text",
                    "value": "Probe Types:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# HTTP GET probe\nlivenessProbe:\n  httpGet:\n    path: /health\n    port: 8080\n    httpHeaders:\n    - name: Authorization\n      value: Bearer token123\n\n# TCP Socket probe\nlivenessProbe:\n  tcpSocket:\n    port: 3306\n\n# Exec probe (run command)\nlivenessProbe:\n  exec:\n    command:\n    - cat\n    - /tmp/healthy\n\n# gRPC probe (K8s 1.24+)\nlivenessProbe:\n  grpc:\n    port: 50051"
                },
                {
                    "type": "text",
                    "value": "Spring Boot Actuator Configuration:"
                },
                {
                    "type": "code",
                    "language": "yaml",
                    "value": "# application.yml for Spring Boot\nmanagement:\n  endpoints:\n    web:\n      exposure:\n        include: health,info,prometheus\n  endpoint:\n    health:\n      probes:\n        enabled: true      # Enable /health/liveness and /health/readiness\n      show-details: always\n  health:\n    livenessState:\n      enabled: true\n    readinessState:\n      enabled: true"
                }
            ]
        }
    ]
}

# Add Kubernetes module
data['modules'].append(kubernetes_module)
print(f"✓ Added Kubernetes & Docker module ({len(kubernetes_module['topics'])} topics)")

# ============================================================
# ADD Missing Topics for 3+ Years Experience
# ============================================================

# Add Exception Handling Best Practices to Spring Boot
exception_handling_content = [
    {
        "type": "text",
        "value": "Proper exception handling is crucial for building robust APIs. Spring Boot provides @ControllerAdvice for centralized exception handling."
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Custom Exception\npublic class ResourceNotFoundException extends RuntimeException {\n    public ResourceNotFoundException(String message) {\n        super(message);\n    }\n}\n\npublic class BadRequestException extends RuntimeException {\n    public BadRequestException(String message) {\n        super(message);\n    }\n}\n\n// Error Response DTO\n@Data\n@Builder\npublic class ErrorResponse {\n    private LocalDateTime timestamp;\n    private int status;\n    private String error;\n    private String message;\n    private String path;\n    private List<FieldError> fieldErrors;  // For validation errors\n    \n    @Data\n    @Builder\n    public static class FieldError {\n        private String field;\n        private String message;\n    }\n}"
    },
    {
        "type": "text",
        "value": "Global Exception Handler:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "@RestControllerAdvice\n@Slf4j\npublic class GlobalExceptionHandler {\n    \n    @ExceptionHandler(ResourceNotFoundException.class)\n    @ResponseStatus(HttpStatus.NOT_FOUND)\n    public ErrorResponse handleNotFound(ResourceNotFoundException ex, \n                                         HttpServletRequest request) {\n        log.error(\"Resource not found: {}\", ex.getMessage());\n        return ErrorResponse.builder()\n            .timestamp(LocalDateTime.now())\n            .status(HttpStatus.NOT_FOUND.value())\n            .error(\"Not Found\")\n            .message(ex.getMessage())\n            .path(request.getRequestURI())\n            .build();\n    }\n    \n    @ExceptionHandler(MethodArgumentNotValidException.class)\n    @ResponseStatus(HttpStatus.BAD_REQUEST)\n    public ErrorResponse handleValidation(MethodArgumentNotValidException ex,\n                                          HttpServletRequest request) {\n        List<ErrorResponse.FieldError> fieldErrors = ex.getBindingResult()\n            .getFieldErrors()\n            .stream()\n            .map(error -> ErrorResponse.FieldError.builder()\n                .field(error.getField())\n                .message(error.getDefaultMessage())\n                .build())\n            .collect(Collectors.toList());\n        \n        return ErrorResponse.builder()\n            .timestamp(LocalDateTime.now())\n            .status(HttpStatus.BAD_REQUEST.value())\n            .error(\"Validation Failed\")\n            .message(\"Invalid input\")\n            .path(request.getRequestURI())\n            .fieldErrors(fieldErrors)\n            .build();\n    }\n    \n    @ExceptionHandler(Exception.class)\n    @ResponseStatus(HttpStatus.INTERNAL_SERVER_ERROR)\n    public ErrorResponse handleGeneric(Exception ex, HttpServletRequest request) {\n        log.error(\"Unexpected error\", ex);\n        return ErrorResponse.builder()\n            .timestamp(LocalDateTime.now())\n            .status(HttpStatus.INTERNAL_SERVER_ERROR.value())\n            .error(\"Internal Server Error\")\n            .message(\"An unexpected error occurred\")\n            .path(request.getRequestURI())\n            .build();\n    }\n}"
    },
    {
        "type": "text",
        "value": "Usage in Controller:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "@RestController\n@RequestMapping(\"/api/users\")\npublic class UserController {\n    \n    @GetMapping(\"/{id}\")\n    public UserDTO getUser(@PathVariable Long id) {\n        return userService.findById(id)\n            .orElseThrow(() -> new ResourceNotFoundException(\n                \"User not found with id: \" + id));\n    }\n    \n    @PostMapping\n    public UserDTO createUser(@Valid @RequestBody CreateUserRequest request) {\n        // @Valid triggers validation, exception handled globally\n        return userService.create(request);\n    }\n}"
    }
]

# Find Spring Boot module and update Global Exception Handling
for module in data['modules']:
    if module['category'] == "Spring Boot Framework":
        for topic in module['topics']:
            if topic['title'] == "Global Exception Handling":
                topic['content'] = exception_handling_content
                print("✓ Updated Global Exception Handling with comprehensive content")
                break
        break

# Add Caching topic to Spring Boot
caching_topic = {
    "title": "Caching with Spring Boot",
    "content": [
        {
            "type": "text",
            "value": "Spring Boot provides caching abstraction that can work with various cache providers like Redis, Ehcache, Caffeine, etc."
        },
        {
            "type": "text",
            "value": "Enable Caching:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "@SpringBootApplication\n@EnableCaching  // Enable caching\npublic class Application {\n    public static void main(String[] args) {\n        SpringApplication.run(Application.class, args);\n    }\n}"
        },
        {
            "type": "text",
            "value": "Caching Annotations:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "@Service\npublic class UserService {\n    \n    // Cache the result - key is method parameter\n    @Cacheable(value = \"users\", key = \"#id\")\n    public User findById(Long id) {\n        log.info(\"Fetching user from DB: {}\", id);  // Only logged on cache miss\n        return userRepository.findById(id).orElse(null);\n    }\n    \n    // Cache with condition\n    @Cacheable(value = \"users\", key = \"#id\", condition = \"#id > 0\")\n    public User findByIdConditional(Long id) {\n        return userRepository.findById(id).orElse(null);\n    }\n    \n    // Update cache when data changes\n    @CachePut(value = \"users\", key = \"#user.id\")\n    public User updateUser(User user) {\n        return userRepository.save(user);\n    }\n    \n    // Remove from cache\n    @CacheEvict(value = \"users\", key = \"#id\")\n    public void deleteUser(Long id) {\n        userRepository.deleteById(id);\n    }\n    \n    // Clear entire cache\n    @CacheEvict(value = \"users\", allEntries = true)\n    public void clearCache() {\n        log.info(\"Cache cleared\");\n    }\n    \n    // Multiple cache operations\n    @Caching(\n        cacheable = @Cacheable(value = \"users\", key = \"#email\"),\n        put = @CachePut(value = \"usersByEmail\", key = \"#email\")\n    )\n    public User findByEmail(String email) {\n        return userRepository.findByEmail(email);\n    }\n}"
        },
        {
            "type": "text",
            "value": "Redis Cache Configuration:"
        },
        {
            "type": "code",
            "language": "yaml",
            "value": "# application.yml\nspring:\n  cache:\n    type: redis\n  redis:\n    host: localhost\n    port: 6379\n    password: secret\n    timeout: 2000ms\n  \n# Cache TTL configuration\nspring:\n  cache:\n    redis:\n      time-to-live: 3600000  # 1 hour in milliseconds"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Custom Redis Cache Configuration\n@Configuration\n@EnableCaching\npublic class RedisCacheConfig {\n    \n    @Bean\n    public RedisCacheManager cacheManager(RedisConnectionFactory factory) {\n        RedisCacheConfiguration config = RedisCacheConfiguration.defaultCacheConfig()\n            .entryTtl(Duration.ofMinutes(30))  // Default TTL\n            .serializeKeysWith(RedisSerializationContext.SerializationPair\n                .fromSerializer(new StringRedisSerializer()))\n            .serializeValuesWith(RedisSerializationContext.SerializationPair\n                .fromSerializer(new GenericJackson2JsonRedisSerializer()));\n        \n        // Different TTL for different caches\n        Map<String, RedisCacheConfiguration> cacheConfigs = new HashMap<>();\n        cacheConfigs.put(\"users\", config.entryTtl(Duration.ofHours(1)));\n        cacheConfigs.put(\"products\", config.entryTtl(Duration.ofMinutes(15)));\n        \n        return RedisCacheManager.builder(factory)\n            .cacheDefaults(config)\n            .withInitialCacheConfigurations(cacheConfigs)\n            .build();\n    }\n}"
        }
    ]
}

# Add to Spring Boot module
for module in data['modules']:
    if module['category'] == "Spring Boot Framework":
        module['topics'].append(caching_topic)
        print("✓ Added Caching with Spring Boot topic")
        break

# Add Microservices Communication topic
microservices_topic = {
    "title": "Microservices Communication",
    "content": [
        {
            "type": "text",
            "value": "Microservices communicate using synchronous (REST, gRPC) or asynchronous (Message Queues) patterns."
        },
        {
            "type": "text",
            "value": "REST Communication with RestTemplate/WebClient:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// RestTemplate (Synchronous, blocking)\n@Service\npublic class OrderService {\n    private final RestTemplate restTemplate;\n    \n    public OrderService(RestTemplateBuilder builder) {\n        this.restTemplate = builder\n            .setConnectTimeout(Duration.ofSeconds(5))\n            .setReadTimeout(Duration.ofSeconds(10))\n            .build();\n    }\n    \n    public User getUser(Long userId) {\n        return restTemplate.getForObject(\n            \"http://user-service/api/users/{id}\", \n            User.class, \n            userId\n        );\n    }\n}\n\n// WebClient (Asynchronous, non-blocking) - Recommended\n@Service\npublic class OrderServiceReactive {\n    private final WebClient webClient;\n    \n    public OrderServiceReactive(WebClient.Builder builder) {\n        this.webClient = builder\n            .baseUrl(\"http://user-service\")\n            .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\n            .build();\n    }\n    \n    public Mono<User> getUser(Long userId) {\n        return webClient.get()\n            .uri(\"/api/users/{id}\", userId)\n            .retrieve()\n            .bodyToMono(User.class)\n            .timeout(Duration.ofSeconds(5))\n            .onErrorResume(e -> Mono.empty());  // Fallback\n    }\n}"
        },
        {
            "type": "text",
            "value": "Feign Client (Declarative REST Client):"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Enable Feign\n@SpringBootApplication\n@EnableFeignClients\npublic class Application {}\n\n// Feign Client Interface\n@FeignClient(name = \"user-service\", fallback = UserClientFallback.class)\npublic interface UserClient {\n    \n    @GetMapping(\"/api/users/{id}\")\n    User getUser(@PathVariable Long id);\n    \n    @PostMapping(\"/api/users\")\n    User createUser(@RequestBody CreateUserRequest request);\n}\n\n// Fallback for Circuit Breaker\n@Component\npublic class UserClientFallback implements UserClient {\n    @Override\n    public User getUser(Long id) {\n        return User.builder().id(id).name(\"Unknown\").build();\n    }\n    \n    @Override\n    public User createUser(CreateUserRequest request) {\n        throw new ServiceUnavailableException(\"User service unavailable\");\n    }\n}"
        },
        {
            "type": "text",
            "value": "Async Communication with Kafka:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Producer\n@Service\n@RequiredArgsConstructor\npublic class OrderEventProducer {\n    private final KafkaTemplate<String, OrderEvent> kafkaTemplate;\n    \n    public void sendOrderCreated(Order order) {\n        OrderEvent event = new OrderEvent(\"ORDER_CREATED\", order);\n        kafkaTemplate.send(\"order-events\", order.getId().toString(), event)\n            .addCallback(\n                result -> log.info(\"Sent: {}\", event),\n                ex -> log.error(\"Failed to send\", ex)\n            );\n    }\n}\n\n// Consumer\n@Service\n@Slf4j\npublic class OrderEventConsumer {\n    \n    @KafkaListener(topics = \"order-events\", groupId = \"inventory-service\")\n    public void handleOrderEvent(OrderEvent event) {\n        log.info(\"Received: {}\", event);\n        \n        switch (event.getType()) {\n            case \"ORDER_CREATED\" -> reserveInventory(event.getOrder());\n            case \"ORDER_CANCELLED\" -> releaseInventory(event.getOrder());\n        }\n    }\n}"
        }
    ]
}

for module in data['modules']:
    if module['category'] == "Spring Boot Framework":
        module['topics'].append(microservices_topic)
        print("✓ Added Microservices Communication topic")
        break

# Add Java Memory Model topic
jmm_topic = {
    "title": "Java Memory Model & Volatile",
    "content": [
        {
            "type": "text",
            "value": "The Java Memory Model (JMM) defines how threads interact through memory. Understanding JMM is crucial for writing correct concurrent code."
        },
        {
            "type": "code",
            "language": "text",
            "value": "Java Memory Structure:\n\n┌─────────────────────────────────────────────────────────────┐\n│                        JVM Memory                            │\n├─────────────────────────────────────────────────────────────┤\n│                                                              │\n│  ┌─────────────────────────────────────────────────────────┐│\n│  │                    HEAP (Shared)                        ││\n│  │  ┌───────────────┐  ┌───────────────┐                   ││\n│  │  │ Young Gen     │  │   Old Gen     │                   ││\n│  │  │ (Eden, S0, S1)│  │  (Tenured)    │                   ││\n│  │  └───────────────┘  └───────────────┘                   ││\n│  │                                                          ││\n│  │  Objects, Instance Variables, Arrays                     ││\n│  └─────────────────────────────────────────────────────────┘│\n│                                                              │\n│  ┌─────────────────────────────────────────────────────────┐│\n│  │                 METASPACE (Java 8+)                      ││\n│  │  Class metadata, Method bytecode, Static variables       ││\n│  └─────────────────────────────────────────────────────────┘│\n│                                                              │\n│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │\n│  │   Thread 1   │  │   Thread 2   │  │   Thread 3   │       │\n│  │    Stack     │  │    Stack     │  │    Stack     │       │\n│  │              │  │              │  │              │       │\n│  │ Local vars   │  │ Local vars   │  │ Local vars   │       │\n│  │ Method calls │  │ Method calls │  │ Method calls │       │\n│  └──────────────┘  └──────────────┘  └──────────────┘       │\n│                                                              │\n└─────────────────────────────────────────────────────────────┘"
        },
        {
            "type": "text",
            "value": "Visibility Problem:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Without volatile - visibility issue\nclass StopThread {\n    private boolean stopRequested = false;  // NOT volatile\n    \n    public void run() {\n        while (!stopRequested) {\n            // Thread may never see updated value!\n            // JVM can cache stopRequested in CPU register\n        }\n    }\n    \n    public void stop() {\n        stopRequested = true;  // Update not visible to other thread\n    }\n}\n\n// With volatile - guaranteed visibility\nclass StopThreadFixed {\n    private volatile boolean stopRequested = false;\n    \n    public void run() {\n        while (!stopRequested) {\n            // Always reads from main memory\n        }\n    }\n    \n    public void stop() {\n        stopRequested = true;  // Immediately visible to all threads\n    }\n}"
        },
        {
            "type": "text",
            "value": "What volatile guarantees:"
        },
        {
            "type": "list",
            "items": [
                "Visibility: Changes are immediately visible to all threads",
                "Ordering: Prevents instruction reordering around volatile access",
                "NOT atomic: volatile does NOT make compound operations atomic (i++ is still not safe)"
            ]
        },
        {
            "type": "code",
            "language": "java",
            "value": "// volatile is NOT enough for compound operations\nclass Counter {\n    private volatile int count = 0;\n    \n    public void increment() {\n        count++;  // NOT atomic! Still a race condition\n        // Read count → Add 1 → Write count\n    }\n}\n\n// Use AtomicInteger instead\nclass SafeCounter {\n    private AtomicInteger count = new AtomicInteger(0);\n    \n    public void increment() {\n        count.incrementAndGet();  // Atomic operation\n    }\n}"
        },
        {
            "type": "text",
            "value": "When to use volatile vs synchronized vs Atomic:"
        },
        {
            "type": "table",
            "headers": ["Use Case", "Solution"],
            "rows": [
                ["Simple flag (stop signal)", "volatile boolean"],
                ["Counter, increment/decrement", "AtomicInteger/AtomicLong"],
                ["Multiple operations need to be atomic", "synchronized block"],
                ["Read-heavy, write-rare", "volatile or ReadWriteLock"],
                ["Complex state changes", "synchronized or Lock"]
            ]
        }
    ]
}

for module in data['modules']:
    if module['category'] == "Multithreading & Concurrency":
        module['topics'].append(jmm_topic)
        print("✓ Added Java Memory Model & Volatile topic")
        break

# Add Transaction Management to Spring Boot
transaction_topic = {
    "title": "Transaction Management",
    "content": [
        {
            "type": "text",
            "value": "@Transactional annotation in Spring manages database transactions declaratively. Understanding propagation and isolation levels is crucial."
        },
        {
            "type": "code",
            "language": "java",
            "value": "@Service\npublic class OrderService {\n    \n    @Transactional  // Default: REQUIRED propagation, DEFAULT isolation\n    public Order createOrder(OrderRequest request) {\n        Order order = orderRepository.save(new Order(request));\n        paymentService.processPayment(order);  // Also transactional\n        inventoryService.reduceStock(order);   // Also transactional\n        return order;\n        // If any step fails, entire transaction rolls back\n    }\n    \n    @Transactional(readOnly = true)  // Optimization for read-only\n    public Order getOrder(Long id) {\n        return orderRepository.findById(id).orElseThrow();\n    }\n    \n    @Transactional(rollbackFor = Exception.class)  // Rollback on checked exceptions\n    public void processOrder(Order order) throws BusinessException {\n        // By default, only RuntimeException triggers rollback\n        // rollbackFor includes checked exceptions\n    }\n    \n    @Transactional(noRollbackFor = EmailException.class)\n    public void completeOrder(Order order) {\n        orderRepository.save(order);\n        emailService.sendConfirmation(order);  // Don't rollback if email fails\n    }\n}"
        },
        {
            "type": "text",
            "value": "Transaction Propagation:"
        },
        {
            "type": "table",
            "headers": ["Propagation", "Behavior"],
            "rows": [
                ["REQUIRED (default)", "Join existing or create new transaction"],
                ["REQUIRES_NEW", "Always create new transaction, suspend existing"],
                ["SUPPORTS", "Use transaction if exists, else non-transactional"],
                ["NOT_SUPPORTED", "Execute non-transactionally, suspend existing"],
                ["MANDATORY", "Must have existing transaction, else exception"],
                ["NEVER", "Must NOT have transaction, else exception"],
                ["NESTED", "Nested transaction within existing (savepoint)"]
            ]
        },
        {
            "type": "code",
            "language": "java",
            "value": "@Service\npublic class AuditService {\n    \n    // Always create new transaction - audit log saved even if main fails\n    @Transactional(propagation = Propagation.REQUIRES_NEW)\n    public void logAudit(String action, String details) {\n        auditRepository.save(new AuditLog(action, details));\n    }\n}\n\n@Service\npublic class OrderService {\n    @Autowired\n    private AuditService auditService;\n    \n    @Transactional\n    public void createOrder(Order order) {\n        orderRepository.save(order);\n        auditService.logAudit(\"ORDER_CREATED\", order.getId());  // Separate transaction\n        \n        if (someCondition) {\n            throw new RuntimeException(\"Order failed\");\n            // Order rolled back, but audit log is SAVED (different transaction)\n        }\n    }\n}"
        },
        {
            "type": "text",
            "value": "Common Pitfall - Self-Invocation:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "@Service\npublic class UserService {\n    \n    public void processUsers(List<User> users) {\n        for (User user : users) {\n            saveUser(user);  // ❌ @Transactional IGNORED!\n            // Self-invocation bypasses proxy\n        }\n    }\n    \n    @Transactional\n    public void saveUser(User user) {\n        userRepository.save(user);\n    }\n}\n\n// Solution 1: Inject self\n@Service\npublic class UserService {\n    @Autowired\n    private UserService self;  // Inject proxy\n    \n    public void processUsers(List<User> users) {\n        for (User user : users) {\n            self.saveUser(user);  // ✓ Goes through proxy\n        }\n    }\n}\n\n// Solution 2: Separate service\n@Service\npublic class UserBatchService {\n    @Autowired\n    private UserService userService;\n    \n    public void processUsers(List<User> users) {\n        users.forEach(userService::saveUser);  // ✓ Goes through proxy\n    }\n}"
        }
    ]
}

for module in data['modules']:
    if module['category'] == "Spring Boot Framework":
        module['topics'].append(transaction_topic)
        print("✓ Added Transaction Management topic")
        break

# Save the updated data
with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("\n" + "="*60)
print("✅ ALL UPDATES COMPLETE!")
print("="*60)

