# Microservice Configuration & Orchestration

This is a legacy repository structure that contains multiple services and a monolithic configuration file.

## Project Structure
- `config/`: Contains the global configuration (Needs refactoring).
- `src/`: Source code for microservices.
  - `auth_service`
  - `payment_service`
  - `user_service`

## Setup
Currently, all services rely on `config/global_config.json`.