#!/usr/bin/env python3
"""Instala uma cópia selecionada sem sobrescrever destinos divergentes."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parents[1] / 'skills/universal/project-context'


def inventory(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts
            and p.suffix != '.pyc'}


def install(destination):
    destination = Path(destination).absolute()
    for p in [destination, *destination.parents]:
        if p.is_symlink() or (hasattr(p, 'is_junction') and p.is_junction()):
            raise ValueError('Destino com link: revise manualmente.')
    if destination.exists():
        if inventory(SOURCE) == inventory(destination):
            return 'Instalação já corresponde à fonte.'
        raise ValueError('Destino divergente; faça backup e revise antes de substituir. Nada sobrescrito.')
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, destination, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    if inventory(SOURCE) != inventory(destination):
        raise ValueError('Cópia incompleta: não usar antes de revisar.')
    return 'Instalação verificada: ' + str(destination)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', required=True, help='Projeto de destino; instalação em .agents/skills')
    args = parser.parse_args()
    try:
        print(install(Path(args.project).resolve(strict=True) / '.agents/skills/project-context'))
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
