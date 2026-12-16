# Reddit archives by community and date

This Python collector keeps one export per community. Each CSV starts with four metadata lines so that a reader can recover the observation window before counting posts.

## Follow the analysis

Start with the [collection summary](data/scraping_summary_20251014_201057.txt). Follow [the collector](main.py) into [API access](reddit_client.py) or [dump processing](dump_processor.py), then [the exporter](data_processor.py). For historical dumps, read the [archive guide](PUSHSHIFT_GUIDE.md).

The October 14, 2025 snapshot spans 12 communities. Their start dates vary, so raw totals do not measure relative posting rates. Keep author identifiers and post text out of shared examples.

## Offline check

```sh
python3 check_export.py
```

## Results and limits

All 12 CSV row counts matched their headers and the report total of 11,153 posts. This checks the files, leaving collection coverage and sampling bias open.

[Collection and setup guide at the original revision](https://github.com/thechenyuzhang/hai-raddit-crawler/blob/45925d49d3649e06c23848394a20198a7f6136d6/README.md)
