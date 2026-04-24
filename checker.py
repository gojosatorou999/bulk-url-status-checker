import asyncio
import aiohttp
import argparse
import sys
from colorama import Fore, Style, init
from datetime import datetime

# Initialize colorama
init(autoreset=True)

async def check_url(session, url, timeout):
    """Checks the status code of a single URL."""
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    try:
        async with session.get(url, timeout=timeout, allow_redirects=True) as response:
            status = response.status
            color = Fore.GREEN if 200 <= status < 300 else Fore.YELLOW if 300 <= status < 400 else Fore.RED
            print(f"[{color}{status}{Style.RESET_ALL}] {url}")
            return {"url": url, "status": status, "error": None}
    except aiohttp.ClientConnectorError:
        print(f"[{Fore.RED}CONN ERR{Style.RESET_ALL}] {url}")
        return {"url": url, "status": None, "error": "Connection Error"}
    except asyncio.TimeoutError:
        print(f"[{Fore.RED}TIMEOUT {Style.RESET_ALL}] {url}")
        return {"url": url, "status": None, "error": "Timeout"}
    except Exception as e:
        print(f"[{Fore.RED}ERROR   {Style.RESET_ALL}] {url} ({str(e)})")
        return {"url": url, "status": None, "error": str(e)}

async def run_checker(urls, concurrency, timeout):
    """Runs the URL checker with a limit on concurrency."""
    connector = aiohttp.TCPConnector(limit_per_host=concurrency)
    timeout_cfg = aiohttp.ClientTimeout(total=timeout)
    
    async with aiohttp.ClientSession(connector=connector, timeout=timeout_cfg) as session:
        tasks = []
        for url in urls:
            tasks.append(check_url(session, url, timeout_cfg))
        
        # Using a semaphore to control concurrency if the connector limit isn't enough
        # But ClientSession connector limit is usually sufficient for simple scripts.
        results = await asyncio.gather(*tasks)
        return results

def main():
    parser = argparse.ArgumentParser(description="Bulk URL Status Checker")
    parser.add_argument("-f", "--file", help="Path to a file containing URLs (one per line)")
    parser.add_argument("-u", "--urls", nargs="+", help="One or more URLs to check")
    parser.add_argument("-c", "--concurrency", type=int, default=10, help="Number of concurrent requests (default: 10)")
    parser.add_argument("-t", "--timeout", type=int, default=10, help="Request timeout in seconds (default: 10)")
    
    args = parser.parse_args()
    
    urls = []
    if args.file:
        try:
            with open(args.file, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"{Fore.RED}Error: File '{args.file}' not found.")
            sys.exit(1)
    
    if args.urls:
        urls.extend(args.urls)
    
    if not urls:
        print(f"{Fore.YELLOW}No URLs provided. Use -u for direct URLs or -f for a file.")
        parser.print_help()
        sys.exit(0)

    print(f"{Fore.CYAN}Starting check for {len(urls)} URLs...{Style.RESET_ALL}\n")
    start_time = datetime.now()
    
    try:
        asyncio.run(run_checker(urls, args.concurrency, args.timeout))
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Check interrupted by user.")
    
    end_time = datetime.now()
    duration = end_time - start_time
    print(f"\n{Fore.CYAN}Finished in {duration.total_seconds():.2f} seconds.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
