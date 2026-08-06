Resumen rápido — cómo construir y ejecutar con Docker

Requisitos previos:
- Docker (y Docker Compose si usas `docker compose`).

Construir imagen y ejecutar (Linux):

```bash
docker compose build
docker compose up
```

Si quieres acceder a la cámara y/o al puerto serie desde el contenedor en Linux, ejecuta:

```bash
# ejemplo para cámara /dev/video0 y modo host
docker compose build
docker run --device /dev/video0:/dev/video0 --network host -v "$PWD":/app --rm robocachipun_app:latest
```

Notas importantes:
- En Windows el acceso directo a la cámara y puertos COM desde contenedores es más complejo; para pruebas rápidas puedes ejecutar la app localmente en el entorno virtual.
- Si necesitas que la imagen sea más ligera o que TensorFlow use GPU, dime tu objetivo y ajusto el `Dockerfile`.

Archivos añadidos:
- [requirements.txt](requirements.txt)
- [Dockerfile](Dockerfile)
- [docker-compose.yml](docker-compose.yml)
