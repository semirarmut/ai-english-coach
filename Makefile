
.PHONY: up down restart build logs db-shell status clean

up:
	docker compose up -d

down:
	docker compose down

restart:
	docker compose restart

build:
	docker compose up --build -d

logs:
	docker compose logs -f

db-shell:
	docker compose exec db psql -U english_user -d english_coach

status:
	docker compose ps

clean:
	docker compose down --rmi local
