# Listing Metadata Python SDK

Python client for eBay listing reference data: catalog, charity, marketplace metadata, and taxonomy.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-listing-metadata-python-sdk/):

```bash
pip install ebay-listing-metadata-python-sdk
```

## Usage

```python
from ebay_listing_metadata import ListingMetadataClient, ListingMetadataConfiguration

config = ListingMetadataConfiguration()
config.set_access_token("<user access token>")
client = ListingMetadataClient(config)
```

The facade exposes `client.catalog`, `client.charity`, `client.metadata`, `client.taxonomy`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
