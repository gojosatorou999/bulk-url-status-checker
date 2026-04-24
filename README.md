# Bulk URL Status Checker

A high-performance CLI tool to check the HTTP status codes of multiple URLs in bulk. Built with Python using `asyncio` and `aiohttp` for maximum efficiency.

## Features

- **Asynchronous Execution**: Uses non-blocking I/O to check hundreds of URLs in seconds.
- **Bulk Handling**: Load URLs from a file or pass them directly via CLI arguments.
- **Configurable Concurrency**: Control how many requests are sent simultaneously.
- **Colored Output**: Easy-to-read status results (Green for 2xx, Yellow for 3xx, Red for 4xx/5xx/Errors).
- **Timeout Protection**: Automatically skips slow or unresponsive servers.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/USER_NAME/url-status-batch-checker.git
   cd url-status-batch-checker
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Check specific URLs
```bash
python checker.py -u google.com github.com example.org
```

### Check URLs from a file
Create a text file (e.g., `list.txt`) with one URL per line:
```text
google.com
https://github.com
http://invalid-url-test.com
```

Run the checker:
```bash
python checker.py -f list.txt
```

### Advanced Options
- `-c` or `--concurrency`: Set number of concurrent requests (default: 10).
- `-t` or `--timeout`: Set request timeout in seconds (default: 10).

Example:
```bash
python checker.py -f large_list.txt -c 50 -t 5
```

## How it Handles Requests

The tool leverages **Python's `asyncio` library** combined with **`aiohttp`**. 

1. **Event Loop**: It doesn't wait for one request to finish before starting the next. Instead, it schedules all requests on an asynchronous event loop.
2. **TCP Connector**: Manages a pool of connections, reusing them where possible to reduce overhead.
3. **Graceful Error Handling**: Catching connection errors, DNS resolution failures, and timeouts without crashing the entire batch.
4. **Follow Redirects**: By default, it follows HTTP redirects (301, 302) to get the final destination status.

## License

MIT
