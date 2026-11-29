# Лабораторная работа 7: GitOps

Рабочий публичный репозиторий варианта 32: приложение `alerts`, порт `8112`, namespace `gitops32`, две реплики. Каталог `app/` содержит приложение и Dockerfile, `infra/` — манифесты Deployment и Service, `argocd/` — Application, `.github/workflows/` — CI.

## Локальная проверка

```powershell
cd app
python -m unittest discover -s tests -v
cd ..
docker build -t alerts:local ./app
kind load docker-image alerts:local --name gitops-lab
kubectl apply -f argocd/application.yaml
kubectl -n gitops32 get deploy,svc,pods
```

После изменения `app/**` и отправки в `main` GitHub Actions выполняет тесты, публикует образ в GHCR с тегом SHA коммита и обновляет `infra/deployment.yaml`. Argo CD считывает `infra/` из этой ветки и применяет обновление к `gitops32`.
