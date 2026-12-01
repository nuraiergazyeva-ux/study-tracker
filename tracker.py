"""Трекер учёбы: записывает, сколько времени вы потратили на изучение разных тем."""
import argparse
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

DATA_FILE = Path("study_log.json")


def load_log(path=DATA_FILE):
    """Читает записи из файла. Если файла нет, возвращает пустой список."""
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def save_log(entries, path=DATA_FILE):
    with path.open("w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)


def add_entry(entries, subject, minutes, note=""):
    if minutes <= 0:
        raise ValueError("Минуты должны быть больше нуля")
    entry = {
        "date": date.today().isoformat(),
        "subject": subject,
        "minutes": minutes,
        "note": note,
    }
    entries.append(entry)
    return entry

def delete_entry(entries, number):
    """Удаляет запись по номеру (нумерация с 1, как в списке)."""
    if number < 1 or number > len(entries):
        raise ValueError(f"Нет записи с номером {number}")
    return entries.pop(number - 1)


def total_by_subject(entries):
    """Считает общее количество минут по каждой теме."""
    totals = defaultdict(int)
    for e in entries:
        totals[e["subject"]] += e["minutes"]
    return dict(totals)


def format_minutes(minutes):
    h, m = divmod(minutes, 60)
    return f"{h} ч {m} мин" if h else f"{m} мин"


def main():
    parser = argparse.ArgumentParser(description="Трекер учёбы")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="добавить занятие")
    p_add.add_argument("subject", help="тема, например Python")
    p_add.add_argument("minutes", type=int, help="сколько минут занимались")
    p_add.add_argument("--note", default="", help="заметка")

    sub.add_parser("list", help="показать все занятия")
    p_del = sub.add_parser("delete", help="удалить занятие по номеру")
    p_del.add_argument("number", type=int, help="номер из команды list")
    sub.add_parser("stats", help="показать итоги по темам")

    args = parser.parse_args()
    entries = load_log()

    if args.command == "add":
        try:
            add_entry(entries, args.subject, args.minutes, args.note)
        except ValueError as err:
            print(f"Ошибка: {err}")
            return
        save_log(entries)
        print(f"Записано: {args.subject}, {format_minutes(args.minutes)}")
    elif args.command == "list":
        if not entries:
            print("Пока нет записей.")
        for e in entries:
            note = f" ({e['note']})" if e["note"] else ""
            for number, e in enumerate(entries, start=1):
             note = f" ({e['note']})" if e["note"] else ""
            print(f"{number}. {e['date']}  {e['subject']}  {format_minutes(e['minutes'])}{note}")
    elif args.command == "delete":
        try:
            removed = delete_entry(entries, args.number)
        except ValueError as err:
            print(f"Ошибка: {err}")
            return
        save_log(entries)
        print(f"Удалено: {removed['subject']}, {format_minutes(removed['minutes'])}")
    elif args.command == "stats":
        totals = total_by_subject(entries)
        if not totals:
            print("Пока нет записей.")
        for subject, minutes in sorted(totals.items(), key=lambda x: -x[1]):
            print(f"{subject}: {format_minutes(minutes)}")


if __name__ == "__main__":
    main()
