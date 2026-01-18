# Архиватор / распаковщик на Python

Утилита выполняет архивирование и распаковку файлов/директорий с использованием алгоритмов bz2 и zstd.
Выбор режима работы определяется автоматически по расширению целевого файла.

### Возможности

- Архивация директории или файла

- Распаковка архива в директорию

- Поддерживаемые форматы:
    - .zst — алгоритм zstd
    - .bz2 — алгоритм bz2

Автоматическое создание .tar при архивировании каталога

Ключ --benchmark показывает время выполнения операции

**Шаблон запуска**

python lab1.py SOURCE TARGET [--benchmark]

**Примеры запуска**

- python lab1.py data.txt data.txt.zst

- python lab1.py data.txt data.txt.bz2

- python lab1.py folder archive.zst

- python lab1.py folder archive.bz2

- python lab1.py archive.zst output_dir

- python lab1.py archive.bz2 output_dir