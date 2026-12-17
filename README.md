# Plan a VMware cutover

Test a migration wave against its outage window using final deltas and per-VM throughput. Includes a 24-point production readiness workbook.

## What this proves

That a migration wave can be checked against its outage window before cutover: `wave.py` estimates the final-delta copy for each sequential batch from per-VM throughput, adds per-batch overhead and a reserve, reports the margin against the window, and exits with code 2 when the wave does not fit.

```mermaid
flowchart TD
  A[Inventory] --> B[Parallel batches]
  B --> C[Slowest transfer per batch]
  C --> D[Add checks and reserve]
```

## Run the example

Use Python 3.9+. Replace the synthetic rows with pilot data. VMs in the same batch transfer concurrently. Batches run in sequence. Enter throughput observed under that concurrency. Other minutes cover shutdown, conversion, startup and application checks once per batch. Reserve applies once per wave. Initial copies are excluded. A shortfall returns exit code 2.

```sh
python3 wave.py sample.csv --window 90 --other 22 --reserve 10
```

![Example run](example.png)

[Field guide](https://thomasphall.github.io/posts/vmware-precopy-rosa-cutover/) · [Thomas Hall](https://github.com/thomasphall)

Personal project. Linked articles and excerpts by Thomas Hall are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## License

Code in this repository is licensed under the [Apache License 2.0](LICENSE).
