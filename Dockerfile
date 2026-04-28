FROM eclipse-temurin:21-jdk AS build

WORKDIR /app
COPY backend/ backend/
COPY frontend/ frontend/

WORKDIR /app/backend
RUN chmod +x mvnw && ./mvnw clean package -s settings-local.xml -DskipTests -q

FROM eclipse-temurin:21-jre

WORKDIR /app
COPY --from=build /app/backend/target/datalens.jar datalens.jar

RUN apt-get update && apt-get install -y sqlite3 && rm -rf /var/lib/apt/lists/*

COPY sample.db sample.db

EXPOSE 8085

ENTRYPOINT ["java", "-jar", "datalens.jar", "--server.port=8085"]
