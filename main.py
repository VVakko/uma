from pathlib import Path
import argparse
import logging
import os
import sys
from dotenv import load_dotenv
import coloredlogs

#from app.worker import RMQConsumer


basedir = Path(__file__).parent.resolve()

dotenv_path = basedir / '.env'
if dotenv_path.exists():
    load_dotenv(dotenv_path, override=True)


def uma_print_info():
    logging.info("Отображение информации о приборах учёта")


def main():
    # Парсинг аргументов командной строки
    parser = argparse.ArgumentParser(description='Автоматизация приборов учёта')
    parser.add_argument(
        '--info', action='store_true', help='Показать информацию о приборах учёта'
    )
    parser.add_argument(
        '--debug', action='store_true', help='Включить debug режим'
    )
    # Если не передано ни одного аргумента
    if len(sys.argv) == 1:
        parser.print_help()
        return

    args = parser.parse_args()

    # Инициализация логирования
    log_format = '%(asctime)s %(levelname).3s\t%(funcName)s: %(message)s'
    if args.debug or os.environ.get('DEBUG') == '1':
        log_level = logging.DEBUG
    else:
        log_level = logging.INFO
    coloredlogs.install(level=log_level, fmt=log_format)

    # Отображение информации о приборах учёта
    if args.info:
        uma_print_info()


if __name__ == "__main__":
    main()
