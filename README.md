# Architecture Web Distribuée – Eureka

**Équipe :** _(Houssem Kanzari
               Salim Ben Bhaaben
               Moetez Ben Attia
               Tasnim Tlilli 
               Firas Ncibi )_

| Microservice | Technologie | Port | Nom dans Eureka |
|---|---|---|---|
| eureka | Spring Boot | 8761 | – |
| candidat | Spring Boot + H2 | 8081 | CANDIDAT |
| job | Spring Boot + MySQL | 8082 | JOB |
| canditature | Spring Boot | 8085 | CANDITATURE |
| meeting | Node.js / Express | 8083 | MEETING |
| notification | Python / FastAPI | 8084 | NOTIFICATION |

## Lancement (dans cet ordre)

```bash
# 1. Eureka Server  -> http://localhost:8761
cd microservices/eureka && mvn spring-boot:run

# 2. Clients Spring Boot
cd microservices/candidat     && mvn spring-boot:run
cd microservices/job          && mvn spring-boot:run   # MySQL requis
cd microservices/canditature  && mvn spring-boot:run

# 3. Meeting (Node.js) – 2 instances
cd microservices/meeting && npm install
PORT=8083 npm start
PORT=8093 npm start

# 4. Notification (Python) – 2 instances
cd microservices/notification && pip install -r requirements.txt
PORT=8084 python -m uvicorn app.main:app --port 8084
PORT=8094 python -m uvicorn app.main:app --port 8094
```

Windows PowerShell : `$env:PORT=8093; npm start`

Seconde instance d'un service Spring Boot :
`mvn spring-boot:run -Dspring-boot.run.arguments=--server.port=8091`

## Capture du dashboard Eureka
![Dashboard Eureka](docs/eureka-dashboard.png)

## Capture du dashboard Eureka
![Dashboard Eureka](docs/c2.png)