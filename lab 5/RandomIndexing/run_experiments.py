"""
Kör alla experiment i uppgift 3 (DD1418 lab 5) och sparar resultaten
i experiment_results.md.
 
Kör från mappen 05-RandomIndexing:
    python run_experiments.py
"""
import contextlib
import io
import time
from collections import defaultdict

import numpy as np

from RandomIndexing import RandomIndexing
from VectorTester import VectorTester

DATA = 'data'
OUTPUT = 'experiment_results.md'
WORDS = ['harry', 'ron', 'hermione', 'gryffindor', 'wand',
         'broom', 'good', 'evil', 'red', 'the']
SEED = 0

# (rubrik, vänsterfönster, högerfönster, dimension, nollskilda, normalisera, metrik)
# Experiment med samma fönster ligger efter varandra, så att texterna
# bara behöver bearbetas om när fönstret ändras.
EXPERIMENTS = [
    ('Baslinje (d=2000, 100 nollskilda = 5 %)', 2, 2, 2000, 100, False, 'cosine'),

    ('Dim/gleshet: d=10, 1 nollskilt (5 % = 0,5, avrundat till 1)', 2, 2, 10, 1, False, 'cosine'),
    ('Dim/gleshet: d=10, 5 nollskilda (50 %)', 2, 2, 10, 5, False, 'cosine'),
    ('Dim/gleshet: d=10, 8 nollskilda (80 %)', 2, 2, 10, 8, False, 'cosine'),
    ('Dim/gleshet: d=100, 5 nollskilda (5 %)', 2, 2, 100, 5, False, 'cosine'),
    ('Dim/gleshet: d=100, 50 nollskilda (50 %)', 2, 2, 100, 50, False, 'cosine'),
    ('Dim/gleshet: d=100, 80 nollskilda (80 %)', 2, 2, 100, 80, False, 'cosine'),

    ('Metrik: euclidean, ej normaliserat', 2, 2, 2000, 100, False, 'euclidean'),
    ('Metrik: cosine, normaliserat', 2, 2, 2000, 100, True, 'cosine'),
    ('Metrik: euclidean, normaliserat', 2, 2, 2000, 100, True, 'euclidean'),

    ('Fönster 0+0', 0, 0, 2000, 100, False, 'cosine'),
    ('Fönster 3+3', 3, 3, 2000, 100, False, 'cosine'),
    ('Fönster 10+10', 10, 10, 2000, 100, False, 'cosine'),
    ('Fönster 0+3 (bara höger)', 0, 3, 2000, 100, False, 'cosine'),
    ('Fönster 3+0 (bara vänster)', 3, 0, 2000, 100, False, 'cosine'),
    ('Fönster 0+10 (bara höger)', 0, 10, 2000, 100, False, 'cosine'),
    ('Fönster 10+0 (bara vänster)', 10, 0, 2000, 100, False, 'cosine'),
]


def process(left, right):
    ri = RandomIndexing(left_window_size=left, right_window_size=right)
    # Tysta utskrifterna "Processed ... tokens" från process_files
    with contextlib.redirect_stdout(io.StringIO()):
        ri.process_files(DATA)
    return ri


def build_vectors(ri, dimension, non_zero, normalize):
    ri.dimension = dimension
    ri.non_zero = non_zero
    np.random.seed(SEED)  # samma slumptal varje gång -> reproducerbart
    ri.create_word_vectors()
    if normalize:
        ri.normalize_word_vectors()


def make_tester(ri):
    vt = VectorTester()
    # VectorTester har klassattribut som delas mellan alla instanser,
    # så vi ger varje tester egna instansattribut.
    vt.word2id = defaultdict(lambda: None, ri.word2id)
    vt.id2word = ri.id2word
    vt.vector = ri.cv
    vt.dimension = ri.dimension
    vt.nbrs = None  # tvinga find_nearest att bygga en ny kNN-modell
    return vt


def format_result(title, settings, seconds, words, neighbors):
    lines = [f'## {title}', '', settings + f' — tid: {seconds:.0f} s', '',
             '| Ord | Närmaste grannar (avstånd) |', '|---|---|']
    for word, nbrs in zip(words, neighbors):
        others = [f'{w} ({d})' for w, d in nbrs if w != word]
        lines.append(f'| {word} | {", ".join(others)} |')
    return '\n'.join(lines) + '\n\n'


def main():
    with open(OUTPUT, 'w', encoding='utf-8') as f:
        f.write('# Resultat uppgift 3: Random Indexing\n\n')
        f.write(f'Seed: {SEED}. Avstånd: cosine = 1 - cosinuslikhet.\n\n')

    ri = None
    current_window = None
    for i, (title, left, right, dim, nz, norm, metric) in enumerate(EXPERIMENTS, 1):
        print(f'\n[{i}/{len(EXPERIMENTS)}] {title}')
        start = time.time()

        if (left, right) != current_window:
            print(f'  Bearbetar texterna med fönster {left}+{right} ...')
            ri = None  # släpp gamla datapunkter innan nya skapas
            ri = process(left, right)
            current_window = (left, right)

        build_vectors(ri, dim, nz, norm)
        vt = make_tester(ri)
        neighbors = vt.find_nearest(WORDS, k=5, metric=metric)

        settings = (f'fönster={left}+{right}, d={dim}, nollskilda={nz}, '
                    f'normaliserat={"ja" if norm else "nej"}, metrik={metric}')
        text = format_result(title, settings, time.time() - start, WORDS, neighbors)

        # Skriv efter varje experiment, så att resultaten finns kvar även om något kraschar
        with open(OUTPUT, 'a', encoding='utf-8') as f:
            f.write(text)
        print(text)

    print(f'Klart! Resultaten finns i {OUTPUT}')


if __name__ == '__main__':
    main()