from pathlib import Path

root = Path('~/Desktop/ml_bootcamp').expanduser()
(root / 'data').mkdir(parents=True, exist_ok=True)
(root / 'reports').mkdir(exist_ok=True)
(root /'src').mkdir(exist_ok=True)
(root /'artifacts').mkdir(exist_ok=True)

print('MacBook Pro project skeleton is ready!')