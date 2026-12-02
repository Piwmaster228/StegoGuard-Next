# Состояние проекта

## Этап 1 — инициализация

Статус: завершён
Дата: 2026-12-02

### Выполненные задачи

- Создан отдельный проект в `D:\diplom\StegoGuard-Next`.
- Старый проект `D:\diplom\StegoGuard` не изменялся.
- Создана структура каталогов для конфигураций, данных, исходников, тестов, скриптов, чекпойнтов, результатов, документации и будущего приложения.
- Добавлены `README.md`, `AGENTS.md`, `pyproject.toml` и `.gitignore`.
- Подготовлено отдельное окружение `.venv` на Python 3.11.9.
- Установлены PyTorch 2.5.1+cu124, NumPy 2.4.6, psutil 6.1.1, PyYAML 6.0.4 и pytest 8.4.2.
- Добавлены диагностические скрипты `scripts/check_environment.py` и `scripts/check_cuda.py`.
- Добавлен smoke-тест PyTorch в `tests/test_smoke.py`.
- Инициализирован Git и создан первый коммит каркаса проекта.

### Архитектурные решения

- Исходный пакет размещается в `src/stego_guard`.
- Зависимости и команды фиксируются в `pyproject.toml`.
- Данные, веса, кэш и результаты исключаются из Git.
- CUDA-проверка выполняется отдельной командой и малой матричной операцией.
- На этапе 1 нейросети и пользовательский интерфейс не создаются.

### Команды запуска

```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install torch==2.5.1 --index-url https://download.pytorch.org/whl/cu124 --no-deps
python -m pip install -e ".[dev]"
python scripts\\check_environment.py
python scripts\\check_cuda.py
python -m pytest
```

### Метрики и результаты

- Python: 3.11.9.
- ОС: Windows 10, AMD64, 12 логических ядер, 31.86 ГБ RAM, доступно 15.42 ГБ RAM на момент последней проверки.
- Диск: C: свободно 59.91 ГБ, D: свободно 112.83 ГБ на момент последней проверки.
- GPU: NVIDIA GeForce RTX 3060 Laptop GPU, драйвер 617.14, 6144 MiB, свободно 4803 MiB, 1 устройство.
- PyTorch: 2.5.1+cu124, CUDA runtime 12.4, `cuda_available=True`.
- CUDA-операция: `PASS`, матричный результат `11.0`.
- Тесты: `2 passed in 2.72s`.

### Ошибки и ограничения

- WMI-команды `Get-CimInstance` и `Get-Volume` в текущей среде завершаются отказом в доступе. Для диагностики предусмотрены `psutil`, `shutil.disk_usage` и `nvidia-smi`.
- Первая установка из обычного PyPI дала CPU-сборку PyTorch. Окружение было пересоздано, после чего установлена официальная CUDA 12.4-сборка.

### Созданные файлы

- `README.md`
- `AGENTS.md`
- `pyproject.toml`
- `.gitignore`
- `src/stego_guard/__init__.py`
- `src/stego_guard/runtime.py`
- `scripts/check_environment.py`
- `scripts/check_cuda.py`
- `tests/test_smoke.py`
- `docs/PROJECT_STATE.md`
- `.gitignore`

### Следующий этап

Следующий этап — спроектировать манифесты и правила разбиения данных без изменения исходных датасетов.
