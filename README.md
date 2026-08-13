# Stripe Checkout — тестовое задание

Django-приложение с интеграцией Stripe Checkout: страница товара с кнопкой
покупки, создание платёжной сессии на бэкенде и редирект на форму оплаты
Stripe.

## Стек

- Python 3.14, Django
- stripe (Python SDK)
- SQLite
- Docker / Docker Compose

## Функциональность

- `GET /` — список товаров
- `GET /item/<id>/` — страница товара с кнопкой «Купить»
- `GET /buy/<id>/` — создаёт Stripe Checkout Session, возвращает `{id, url}`
- `GET /success` — страница после успешной оплаты (проверяет статус сессии)
- `GET /cancel` — страница отменённой оплаты
- `/admin/` — админка Django для управления товарами

## Запуск через Docker

### 1. Настроить переменные окружения

Скопируйте `.env.example` в `.env` и заполните своими значениями:

```bash
cp .env.example .env
```

```env
SECRET_KEY=django-insecure-любой-случайный-набор-символов
DEBUG=True
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLISHABLE_KEY=pk_test_...
ALLOWED_HOSTS=localhost,127.0.0.1
```

Тестовые ключи Stripe можно взять в [Stripe Dashboard](https://dashboard.stripe.com/test/apikeys)
(тестовый режим, ключи начинаются с `sk_test_` / `pk_test_`).

### 2. Собрать и запустить

```bash
docker compose up --build
```

Приложение будет доступно на [http://127.0.0.1:8000](http://127.0.0.1:8000)

### 3. Создать суперпользователя (для доступа в админку)

В отдельном терминале, пока контейнер запущен:

```bash
docker compose exec web python manage.py createsuperuser
```

Админка: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

### 4. Добавить тестовые товары

Зайдите в админку → раздел **Item** → добавьте один или несколько товаров
(поля `name`, `description`, `price`).

## Тестовая оплата

Проект использует Stripe в **тестовом режиме**. Для оплаты на форме Checkout
используйте тестовую карту:

```
Номер карты: 4242 4242 4242 4242
Срок действия: любая дата в будущем
CVC: любые 3 цифры
Имя/индекс: любые значения
```

## Запуск без Docker (локально)

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux/macOS

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```