"""Evaluate the model over the control settings available in the browser."""
import csv
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def axis(key, label, values, default):
    return [key, label, values, default]


def metric(key, label, unit="", scale=1, decimals=2):
    return [key, label, unit, scale, decimals]


def spec():
    """Axes, displayed metrics, row label and context for this experiment."""
    axes = [
        axis('threshold', 'Review threshold (points)', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 20, 25, 30, 40, 55, 65], 9),
    ]
    metrics = [
        metric('score', 'Anomaly score', ' pts'),
        metric('temp_points', 'Temperature term', ' pts'),
        metric('vib_points', 'Vibration term', ' pts'),
    ]
    return axes, metrics, 'case', (
        'A score reaching the threshold triggers review. Compare each reading twice. Fixed '
        'assumes half load and adjusted uses the observed load. Temperature and vibration '
        'residuals are scaled by 2 °C and 0.25 mm/s.'
    )


def generate():
    axes, metrics, label, context = spec()
    table = {}
    indices = [range(len(a[2])) for a in axes]
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "results.csv"
        for point in product(*indices):
            options = []
            for (key, _, values, _), i in zip(axes, point):
                options.extend(["--" + key, str(values[i])])
            subprocess.run(
                [sys.executable, "lab.py", *options, "--csv", str(target)],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
            )
            with target.open(encoding="utf-8", newline="") as stream:
                header, *rows = csv.reader(stream)
            if not rows or label not in header or any(m[0] not in header for m in metrics):
                raise ValueError(f"Unexpected data for {options}")
            table[",".join(map(str, point))] = rows
    return dict(
        axes=axes, metrics=metrics, label=label, context=context,
        header=header, table=table,
    )
