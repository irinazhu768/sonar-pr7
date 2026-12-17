# sonar-pr7 — статичний аналіз у SonarQube

Практична робота № 7 «Статичний аналіз коду за допомогою SonarQube».
Студентка: Жуковська Ірина, група З-41, номер у журналі 14, **варіант 4** — розрахунок знижки.
Мова: Python.

## Запуск SonarQube
```
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
```
Відкрити http://localhost:9000, увійти, змінити пароль адміністратора, створити токен
(My Account → Security → Generate Token).

## Аналіз (sonar-scanner у Docker)
```
docker run --rm -e SONAR_HOST_URL=http://host.docker.internal:9000 -e SONAR_TOKEN=<токен> -v "%cd%:/usr/src" sonarsource/sonar-scanner-cli
```
Параметри проєкту — у `sonar-project.properties` (`sonar.projectKey=variant-4`).

## Історія
1. `discount.py` — початкова версія з навмисними проблемами: складна функція з багатьма вкладеними умовами,
   невикористані змінні та імпорти, дубльований код, порівняння `== None`, голий `except`, повторна гілка умови.
2. Виправлена версія: таблиці знижок замість вкладених if, константи замість магічних чисел, одна функція
   підсумку кошика замість дубля, прибрано невикористані змінні.
