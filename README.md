# Reddit archives by community and date

Two communities can have the same number of archived posts and very different observation windows. This collector writes the window and collection time alongside each export so that an analyst can reconstruct what a count means before comparing activity.

I built this pipeline as a research assistant at Stanford HAI. A key design choice was to keep a separate file for each community. That makes it possible to revisit an unusual count in one export without pooling private or sensitive text from unrelated communities.

## Read one file correctly

The first four lines are metadata. A normal CSV reader should start at the fifth line. Here is an illustrative header with invented values and a shortened schema.

```text
# Subreddit: example_community
# Total posts: 2
# Scraped at: 2025-10-14T12:00:00
# Date range: 2025-10-13 to 2025-10-14
id,title,selftext,author,created_utc,...
```

One record may contain quoted line breaks. Counting physical lines can overstate the number of posts. The [checker](check_export.py) uses a CSV parser, requires an ID column and compares each count with both the header and the run summary.

## October 2025 snapshot

| Measure | Observed |
|---|---:|
| Community exports | 12 |
| Total post rows | 11,153 |
| File counts inconsistent with their headers | 0 |

These checks establish agreement among the saved files. Unequal start dates, missing posts and collection limits can still affect the apparent mix of communities. Before comparing rates, restrict the analysis to a common date range and document any gaps.

## Choose a starting point

Start with the [collection summary](data/scraping_summary_20251014_201057.txt). Follow [the collector](main.py) into [API access](reddit_client.py) or [dump processing](dump_processor.py), then [the exporter](data_processor.py). For historical dumps, read the [archive guide](PUSHSHIFT_GUIDE.md).

The October 14, 2025 snapshot spans 12 communities. Their start dates vary, so raw totals do not measure relative posting rates. Keep author identifiers and post text out of shared examples.

For an offline audit, use the existing files and Python 3 from the repository root. For a separate collection environment, install [the dependencies](requirements.txt) in a virtual environment. Read [the configuration](config.py) and choose either historical dumps or authorized API access. These paths have different coverage and access requirements.

```sh
python3 check_export.py
```

For shared reports, use counts and synthetic examples. Keep raw text, account names and logs out of screenshots. A useful next check would count repeated post IDs across files without displaying those IDs.

[Collection and setup guide (archive)](https://github.com/thechenyuzhang/hai-raddit-crawler/blob/45925d49d3649e06c23848394a20198a7f6136d6/README.md)
