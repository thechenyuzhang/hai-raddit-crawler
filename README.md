# How much of a Reddit community does an export represent?

In the [October 14, 2025 collection summary](data/scraping_summary_20251014_201057.txt), one community contributed **999 posts** and another **1,000**. Their counts differ by one. Their earliest observed dates differ by eight days.

I built this collection pipeline as a research assistant at Stanford HAI. I kept each community in its own export with the dates, record count and collection time attached. That makes it possible to spot a sampling problem before opening a single post.

| Anonymized export | Earliest date | Latest date | Rows |
|---|---|---|---:|
| A | October 4 | October 14 | 999 |
| B | October 12 | October 14 | 1,000 |

For a comparison I would first restrict both exports to October 12–14, check whether the boundary days are complete and inspect any collection caps. Dividing the original counts by the span of observed dates assumes continuous coverage. The metadata alone cannot justify that assumption.

## Follow a post through the collector

[The entry point](main.py) can use [authorized Reddit access](reddit_client.py) or [historical dump processing](dump_processor.py). These paths can yield different time coverage. The [exporter](data_processor.py) preserves the context for each community. For historical files, see the [Pushshift guide](PUSHSHIFT_GUIDE.md).

## Audit the snapshot

```sh
python3 check_export.py
```

The [offline audit](check_export.py) reconciles **11,153 rows in 12 CSVs** against the counts in their headers and the total in the saved run summary. All 12 files agreed. A useful additional check would count repeated post IDs across exports while keeping the identifiers private.

<details>
<summary>Read the four metadata lines and configure a separate collection</summary>

The first four lines are metadata. A normal CSV reader should start at the fifth line. Here is an illustrative header with invented values and a shortened schema.

```text
# Subreddit: example_community
# Total posts: 2
# Scraped at: 2025-10-14T12:00:00
# Date range: 2025-10-13 to 2025-10-14
id,title,selftext,author,created_utc,...
```

One record may contain quoted line breaks. Counting physical lines can overstate the number of posts. The [checker](check_export.py) uses a CSV parser, requires an ID column and compares each count with both the header and the run summary.

For a separate collection environment, install [the dependencies](requirements.txt) in a virtual environment. Read [the configuration](config.py) and choose either historical dumps or authorized API access. These paths have different coverage and access requirements.

Use aggregate counts and invented examples in reports. Author identifiers, post text and collection logs can contain sensitive information.

[Collection and setup guide (archive)](https://github.com/thechenyuzhang/hai-raddit-crawler/blob/45925d49d3649e06c23848394a20198a7f6136d6/README.md)

</details>
