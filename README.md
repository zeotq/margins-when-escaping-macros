# margins-when-escaping-macros

### Jump to

- [English](#english-eu)
- [Русский](#русский-ru)

## English (EU)

A small set of scripts for cleaning up multiline macros: aligning backslashes ("\") and normalizing spaces before them.

---

### Quick links by language

- **Python (English)** — `eu/format.py`
  - Aligns backslashes in a column. Also supports `-r` mode to normalize spaces before the backslash to a single space.
- **Python (Русский)** — `ru/format.py`
  - Same functionality, with output messages localized to Russian.
- **Node.js (planned)** — will be added later (e.g., in `js/` or `node/`).

---

### Usage

- Process files in-place (files are overwritten):

```bash
python eu/format.py -f path/to/file1.c path/to/file2.h
```

- Mode that reduces/normalizes spaces before `\\`:

```bash
python eu/format.py -r -f path/to/file.c
```

- Russian version:

```bash
python ru/format.py -f path/to/file.c
```

> Note: Scripts expect UTF-8 encoding for input files.

---

### Notes

- Scripts modify files in place — consider making a backup or using version control.



## Русский (RU)

Небольшой набор скриптов для приведения в порядок многострочных макросов: выравнивание обратных слэшей ("\") и нормализация пробелов перед ними.

---

### Быстрые ссылки на скрипты по языкам

- **Python (English)** — `eu/format.py`
  - Выравнивает обратные слэши по столбцу. Также поддерживает режим `-r` для приведения пробелов перед слэшем к одному пробелу.
- **Python (Русский)** — `ru/format.py`
  - То же самое, локализованный вывод на русском языке.
- **Node.js (будет)** — будет добавлен позже (например, в `js/` или `node/`).

---

### Как использовать

- Обработка файлов на месте (файлы перезаписываются):

```bash
python eu/format.py -f path/to/file1.c path/to/file2.h
```

- Режим, который уменьшает/нормализует пробелы перед `\\`:

```bash
python eu/format.py -r -f path/to/file.c
```

- Русская версия:

```bash
python ru/format.py -f path/to/file.c
```

> Примечание: Скрипты ожидают UTF-8 кодировку входных файлов.

---

### Примечания

- Скрипты изменяют файлы на месте — рекомендуется предварительно сделать резервную копию или использовать систему контроля версий.

---
