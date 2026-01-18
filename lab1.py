import argparse
import bz2
from compression import zstd
import tarfile
import time
from pathlib import Path 


def arhive_file(source_path, target_path, benchmark=False):
    '''
    source_path - исходная папка/файл
    target_path - результат
    '''
    tmp_tar = None
    all_allow_algos = ['.zst', '.bz2']

    source = Path(source_path)
    target = Path(target_path)

    if not source.exists():
        raise FileNotFoundError(f"Источник '{source}' не существует")

    source_ext = source.suffix.lower()
    target_ext = target.suffix.lower()

    if source_ext not in all_allow_algos:
        if source.is_dir():
            tmp_tar = target.with_suffix('.tar')
            with tarfile.open(tmp_tar, 'w') as tar_file:
                tar_file.add(source, arcname=target.name)
            input_path = tmp_tar
        else:
            input_path = source

        if target_ext in all_allow_algos:
            start = time.time()
            compess(input_path, target, target_ext)
            if benchmark:
                print(f'Время выполнения архивации {time.time() - start}')
            if tmp_tar and tmp_tar.exists():
                tmp_tar.unlink()
        else:
            raise ValueError("Неизвестное расширение целевого архива (ожидалось .zst или .bz2)")
    else:
        if target_ext not in all_allow_algos:
            target.mkdir(parents=True, exist_ok=True)
            start = time.time()
            decompress(source, target, source_ext)
            if benchmark:
                print(f'Время выполнения распаковки {time.time() - start}')
        else:
            raise ValueError("Путь для распаковки не может содержать .zst или .bz2")


def decompress(source, target, algo):
    if algo == '.zst':
        data = zstd.decompress(source.read_bytes())
    elif algo == '.bz2':
        data = bz2.decompress(source.read_bytes())
    else:
        raise ValueError("Неизвестное расширение архива (ожидалось .zst или .bz2)")

    path_tar = target / 'tmp_tar_file.tar'
    path_tar.write_bytes(data)

    try:
        with tarfile.open(path_tar, "r") as tar:
            tar.extractall(target)
    finally:
        path_tar.unlink(missing_ok=True)


def compess(source, target, algo):
    if algo == '.zst':
        with open(source, 'rb') as input_file, open(target, 'wb') as output_file:
            output_file.write(zstd.compress(input_file.read()))
    elif algo == '.bz2':
        with open(source, "rb") as input_file, bz2.open(target, "wb") as output_file:
            output_file.write(input_file.read())


def main():
    parser = argparse.ArgumentParser(
        description="Архиватор/распаковщик на основе bz2 и zstd."
    )
    parser.add_argument("source", help="Источник: файл или директория")
    parser.add_argument("target", help="Файл результата (.bz2 или .zst) либо папка для распаковки")
    parser.add_argument("--benchmark", action="store_true", help="Отобразить время выполнения")

    args = parser.parse_args()
    arhive_file(args.source, args.target, args.benchmark)


if __name__ == "__main__":
    main()
