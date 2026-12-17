# Take — вёрстка макета 03.psd

Одностраничный адаптивный сайт на flexbox, стили на LESS.

## Структура

```
index.html          разметка (HTML5); подключает less/style.less и препроцессор js/less.min.js
index-css.html      та же страница с готовым css/style.css (без препроцессора)
less/style.less     исходники стилей (LESS)  ← редактировать этот файл
js/less.min.js      less.js — компилирует .less в браузере
css/style.css       скомпилированный CSS (для проверки в CSS-валидаторе и как запасной вариант)
img/                картинки, вырезанные из PSD (фон шапки, телефон, фото плиток, иконки)
fonts/              Open Sans (300/400/600/700/800) и Merriweather 900 italic, woff2
```

## Как открывать

less.js читает `.less` через XHR, поэтому страницу нужно открывать по http(s) — например, на GitHub Pages или
локальным сервером (`python3 -m http.server`, затем http://localhost:8000/). Если открыть `index.html` двойным кликом
(file://), браузер запретит чтение .less; тогда небольшой скрипт в `index.html` сам подключит `css/style.css`,
и страница выглядит так же.

## Компиляция LESS (для получения css/style.css)

```
npm install -g less
lessc less/style.less css/style.css
```

## Брейкпоинты (max-width)

| Ширина      | Что происходит                                                        |
|-------------|-----------------------------------------------------------------------|
| ≥ 1500 px   | как в макете (холст 1800 px, контейнер 1170 px)                        |
| ≤ 1499 px   | телефон в шапке подстраивается под ширину окна                         |
| ≤ 1299 px   | скрываются вертикальные подписи «takpapp.com»                          |
| ≤ 1199 px   | контейнер резиновый, мозаика плиток тянется на всю ширину              |
| ≤ 991 px    | плитки по 2 в ряд, колонки «details» и подвала перестраиваются         |
| ≤ 767 px    | одна колонка, шапка и телефон друг под другом                          |
| ≤ 575 px    | все плитки в один столбец                                              |

## Валидация

HTML и CSS проверены локально валидатором W3C Nu (`vnu.jar --also-check-css`): ошибок нет.
Единственное сообщение уровня info: текст lorem ipsum при `lang="en"` (так и задумано в макете).

## AMP-версия (задание 11)

```
index-amp.html      AMP-версия страницы (html amp), стили встроены в <style amp-custom> (13 КБ из допустимых 75 КБ)
tools/build_amp.py  скрипт, который собирает index-amp.html из index-css.html и css/style.css:  python3 tools/build_amp.py .
```

Что изменено относительно обычной вёрстки:

* `<html amp>`, обязательный boilerplate-стиль, `<script async src="https://cdn.ampproject.org/v0.js">`, `<link rel="canonical" href="index.html">`;
* все `<img>` заменены на `<amp-img>` с width/height и layout (`fixed` для иконок, `responsive` для телефона в шапке);
* стили — одним встроенным блоком (внешний css в AMP запрещён); `!important` нет; `transition` оставлен только по opacity
  (AMP не разрешает анимировать background-color);
* форма подписки: `method="get"`, абсолютный https-адрес в `action`, `target="_top"`, подключён `amp-form`
  (адрес https://example.com/subscribe — заглушка, замените на свой);
* картинки фонов и шрифты остались прежними (относительные пути `img/…`, `fonts/…`), внешний вид идентичен index-css.html.

В обычные `index.html` и `index-css.html` добавлена строка `<link rel="amphtml" href="index-amp.html">` — по ней поисковик находит AMP-версию.

## Размещение на GitHub Pages

1. Создать репозиторий (например `take-amp`), загрузить в корень ВСЁ содержимое этой папки (index.html, index-amp.html, index-css.html, css/, less/, js/, img/, fonts/).
2. Settings → Pages → Source: «Deploy from a branch», ветка main, папка / (root) → Save.
3. Через 1–2 минуты страницы доступны по адресам  https://<логин>.github.io/take-amp/index.html , …/index-css.html , …/index-amp.html
4. После публикации в `index-amp.html` желательно заменить canonical на полный адрес:
   `<link rel="canonical" href="https://<логин>.github.io/take-amp/index.html">` (в build_amp.py — строка с canonical).

## Проверка AMP и замер в PageSpeed

* Валидность AMP: https://validator.ampproject.org/ (вставить адрес или код index-amp.html) — должно быть «PASS».
* https://pagespeed.web.dev/ → ввести адрес → «Анализировать» → переключатели «Мобильные» и «Компьютер». Для каждой из трёх страниц
  записать: оценку «Производительность», FCP, LCP, TBT, CLS, Speed Index (и при желании остальные баллы).
  Результат каждого прогона немного плавает — лучше сделать по 3 прогона и взять медиану.
