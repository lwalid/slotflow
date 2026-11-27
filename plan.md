# Slotflow — Plan d'apprentissage FastAPI

Application de réservation de créneaux, construite par paliers pour maîtriser FastAPI
et apprendre à travailler efficacement avec Claude Code et Codex.

## Règles du jeu

- **J'écris le code moi-même.** Claude / Codex = mentors et relecteurs.
- Un palier = une branche git = une PR.
- Un palier est terminé quand : tests verts, `ruff` + `mypy` propres, relecture IA faite et comprise.
- Après chaque palier : noter dans la section *Journal* ce que j'ai appris.

### Workflow par palier

1. `git checkout -b palier-N-nom`
2. Demander un plan à Claude (mode plan, Shift+Tab) → le critiquer → l'ajuster
3. Coder moi-même
4. Écrire / compléter les tests
5. `/code-review` dans Claude Code + relecture Codex → comparer les remarques
6. Corriger, comprendre chaque remarque
7. PR → merge → entrée dans le *Journal*

---

## Palier 0 — Ménage et outillage

- [ ] Corriger `pyproject.toml` : `fastapi[standard]` (supprimer la faute `standar`)
- [ ] Retirer `pandas` et `mcp` des dépendances de l'app
- [ ] Ajouter au groupe dev : `pytest`, `pytest-asyncio`, `httpx`, `ruff`, `mypy`
- [ ] `.gitignore` : `__pycache__/`, `.venv/`, `.idea/`, `.env` + `git rm -r --cached` des `.pyc`
- [ ] Supprimer / déplacer `tmp.py`
- [ ] Créer `CLAUDE.md` et `AGENTS.md` (stack, conventions, consigne « je suis en apprentissage »)
- [ ] Configurer ruff + mypy dans `pyproject.toml`

**Concepts :** uv, gestion des dépendances, hygiène de repo, contexte pour agents IA.

## Palier 1 — CRUD des ressources (en mémoire)

Une *ressource* = ce qu'on réserve (salle, coach, médecin…).

- [ ] Structure : `slotflow/main.py`, `slotflow/routers/resources.py`, `slotflow/schemas/`
- [ ] Modèles Pydantic : `ResourceCreate`, `ResourceUpdate`, `ResourceRead`
- [ ] Routes : `POST /resources`, `GET /resources`, `GET /resources/{id}`, `PATCH /resources/{id}`, `DELETE /resources/{id}`
- [ ] Bons codes HTTP (201, 204, 404, 422)
- [ ] Explorer `/docs` et `/redoc`

**Concepts :** `APIRouter`, path/query params, Pydantic v2, `response_model`, `status_code`, `HTTPException`, OpenAPI.

## Palier 2 — Tests

- [ ] `tests/conftest.py` avec fixture `client`
- [ ] Tests de chaque route du palier 1 (cas nominal + erreurs)
- [ ] Tests paramétrés (`pytest.mark.parametrize`)
- [ ] Mesurer la couverture (`pytest-cov`)

**Concepts :** `TestClient`, `httpx.AsyncClient`, fixtures, isolation des tests.

## Palier 3 — Base de données

- [ ] SQLAlchemy 2.0 async (ou SQLModel) + SQLite puis Postgres
- [ ] Dépendance `get_session` via `Depends`
- [ ] Migrations avec Alembic
- [ ] Remplacer le stockage en mémoire
- [ ] Base de test isolée (transaction rollback par test, `dependency_overrides`)

**Concepts :** injection de dépendances, sessions async, migrations, `lifespan`.

## Palier 4 — Disponibilités et créneaux

- [ ] Modèle `Availability` (ressource, jour, heure début/fin, durée d'un slot)
- [ ] Génération des créneaux libres : `GET /resources/{id}/slots?date=...`
- [ ] Validation métier : fin > début, pas de chevauchement de disponibilités
- [ ] Gestion des fuseaux horaires (`zoneinfo`, stocker en UTC)
- [ ] Pagination et filtres

**Concepts :** `field_validator`, `model_validator`, types `datetime`, logique métier testable.

## Palier 5 — Réservations (le cœur)

- [ ] Modèle `Booking` (créneau, utilisateur, statut)
- [ ] `POST /bookings`, `GET /bookings`, `DELETE /bookings/{id}` (annulation)
- [ ] **Empêcher la double réservation** : contrainte d'unicité / exclusion SQL + transactions
- [ ] Renvoyer `409 Conflict` proprement
- [ ] Test de concurrence : N requêtes simultanées sur le même créneau → 1 seule réussit

**Concepts :** transactions, verrouillage (`SELECT ... FOR UPDATE`), contraintes DB, idempotence.

## Palier 6 — Authentification et rôles

- [ ] Inscription / connexion, hash des mots de passe (`pwdlib` / argon2)
- [ ] OAuth2 password flow + JWT
- [ ] Dépendance `get_current_user`
- [ ] Rôles : `client` (réserve) / `manager` (gère ressources et disponibilités)
- [ ] Un client ne voit / n'annule que ses propres réservations

**Concepts :** `OAuth2PasswordBearer`, `Security`, dépendances chaînées, autorisation.

## Palier 7 — Architecture propre

- [ ] Couches : `routers` → `services` → `repositories`
- [ ] Configuration via `pydantic-settings` + `.env`
- [ ] Exceptions métier + handlers globaux
- [ ] Logs structurés
- [ ] Versionner l'API (`/api/v1`)

**Concepts :** séparation des responsabilités, `exception_handler`, middleware.

## Palier 8 — Async avancé et temps réel

- [ ] Mail de confirmation via `BackgroundTasks`
- [ ] (Option) file de tâches : arq / Celery + Redis
- [ ] Rappels automatiques avant un créneau
- [ ] WebSocket : diffusion en temps réel des créneaux réservés

**Concepts :** tâches de fond, event loop, WebSockets.

## Palier 9 — Production

- [ ] `docker-compose.yml` : app + Postgres (+ Redis)
- [ ] Mettre à jour le `Dockerfile` (point d'entrée `slotflow.main:app`)
- [ ] CI GitHub Actions : ruff, mypy, pytest
- [ ] Healthcheck `/health`, rate limiting, CORS
- [ ] Déploiement (Fly.io, Railway, ou VPS)

**Concepts :** conteneurisation, CI/CD, observabilité, sécurité.

---

## Bonus — maîtrise de Claude Code et Codex

- [ ] Écrire une commande / skill perso (ex. `/new-endpoint` qui rappelle mes conventions)
- [ ] Hook Claude Code : lancer `ruff` automatiquement après chaque édition
- [ ] Comparer Claude vs Codex sur une même tâche (palier 5 idéal) et noter les différences
- [ ] Utiliser les worktrees pour essayer deux approches en parallèle

---

## Journal

| Palier | Date | Ce que j'ai appris | Difficultés |
|---|---|---|---|
| 0 | | | |
