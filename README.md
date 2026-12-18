# Paged attention simulator

Compares reserving a fixed contiguous region per request with allocating fixed-size blocks, then shows a request that fails only because free memory is split. It models allocation at final request lengths only: no attention, block tables, sharing or growth over time. It is not vLLM, and its numbers are not benchmarks.

BlogLLM article: <ARTICLE_LINK>

## Run

Python 3, standard library only. From this folder:

```sh
python3 demo.py
python3 test_demo.py
```

## Actual output

```text
<PASTE OUTPUT OF python3 demo.py>
```

## Sources

- PagedAttention paper: https://arxiv.org/abs/2309.06180
