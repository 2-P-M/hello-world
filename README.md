# hello-world

A tiny, well-structured Hello World package in Python — with a CLI, tests, and CI.

## Install

```bash
pip install -e .
```

## Usage

As a CLI:

```bash
hello-world          # Hello, World!
hello-world Ada      # Hello, Ada!
python -m hello_world Grace
```

As a library:

```python
from hello_world import greet

greet()         # "Hello, World!"
greet("Ada")    # "Hello, Ada!"
```

## Develop

```bash
pip install -e '.[dev]'
pytest
```

## Layout

```
src/hello_world/   package source (greeter + CLI)
tests/             pytest suite
```

## License

MIT
