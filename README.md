Запуск контейнера
```bash
docker pull tapkinadel/mispisit-lab1:0.0.1
docker run --rm -p 8080:8080 tapkinadel/mispisit-lab1:0.0.1
```

После запуска страница открывается по адресу: http://localhost:8080

сборка и публикация образа
```bash
docker build -t tapkinadel/mispisit-lab1:0.0.1 .
docker push tapkinadel/mispisit-lab1:0.0.1
```
