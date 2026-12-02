# StegoGuard-Next

StegoGuard-Next — каркас универсального приложения для нейросетевого обнаружения стеганографии в изображениях и сетевом трафике.

## Текущий этап

Этап 1 инициализирует воспроизводимое Python-окружение, структуру данных и автоматические проверки. Модели и пользовательский интерфейс на этом этапе не создаются.

## Запуск

Из PowerShell в корне проекта:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
# Для CUDA 12.4 и RTX 3060
python -m pip install torch==2.5.1 --index-url https://download.pytorch.org/whl/cu124 --no-deps
python -m pip install -e ".[dev]"
python scripts\check_environment.py
python scripts\check_cuda.py
python -m pytest
```

Проверка CUDA должна вывести `cuda_available=True` и успешную операцию на GPU, если драйвер и CUDA-сборка PyTorch доступны.

## Структура

- `configs/` — конфигурации экспериментов.
- `data/raw/` — исходные данные, исключены из Git.
- `data/manifests/` — воспроизводимые списки файлов и разбиений.
- `data/cache/` — кэш, исключён из Git.
- `src/stego_guard/` — исходный код пакета.
- `tests/` — автоматические тесты.
- `scripts/` — диагностические и операционные скрипты.
- `checkpoints/` — веса моделей, исключены из Git.
- `results/` — результаты запусков, исключены из Git.
- `docs/` — документация и состояние проекта.
- `app/` — будущий пользовательский интерфейс.

## Правила

Рабочие правила находятся в [`AGENTS.md`](AGENTS.md). Состояние этапов ведётся в [`docs/PROJECT_STATE.md`](docs/PROJECT_STATE.md).

