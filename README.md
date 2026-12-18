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


## Run output

```text
contiguous admitted=4 used=29 wasted=35
paged      admitted=7 used=44 wasted=12
fragmentation, request=24: {'free': 32, 'largest_hole': 16, 'contiguous_fits': False, 'paged_fits': True}
```

![Demo output](screenshot.png)

Article: https://blogllm.com/p/kv-cache-serving-paged-attention-memory
