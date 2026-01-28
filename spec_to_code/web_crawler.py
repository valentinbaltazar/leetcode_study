"""
=============================================================================
WEB CRAWLER IMPLEMENTATION
=============================================================================

This module contains the web crawler implementations for the coding practice test.

PARTS:
1. Synchronous BFS Web Crawler
2. Same-Domain Filtering Crawler
3. Multi-threaded Crawler with ThreadPoolExecutor
4. Politeness Policy & Duplicate Detection Crawler
"""

import time
import threading
from collections import deque
from urllib.parse import urlparse
from typing import List, Dict, Callable
from concurrent.futures import ThreadPoolExecutor, as_completed


# =============================================================================
# HELPER CLASS (PROVIDED BY INTERVIEWER - DO NOT MODIFY)
# =============================================================================

class MockWebServer:
    """
    Simulates a web server with predefined URL mappings.
    This mimics the get_urls(url) helper function provided in the interview.
    """

    def __init__(self, url_graph: Dict[str, List[str]], latency: float = 0.0):
        """
        Args:
            url_graph: Dictionary mapping URLs to list of URLs found on that page
            latency: Simulated network latency in seconds
        """
        self.url_graph = url_graph
        self.latency = latency
        self.request_count = 0
        self.request_times = []  # Track when requests are made
        self.lock = threading.Lock()

    def get_urls(self, url: str) -> List[str]:
        """
        Fetches all URLs found on the given page.
        This is the helper function mentioned in the interview.

        Args:
            url: The URL to crawl

        Returns:
            List of URLs found on that page, or empty list if URL not found
        """
        if self.latency > 0:
            time.sleep(self.latency)

        with self.lock:
            self.request_count += 1
            self.request_times.append(time.time())

        return self.url_graph.get(url, [])

    def reset_stats(self):
        """Reset request statistics."""
        with self.lock:
            self.request_count = 0
            self.request_times = []


# =============================================================================
# PART 1: SYNCHRONOUS BFS WEB CRAWLER (25 points)
# Time suggestion: 20 minutes
# =============================================================================
"""
REQUIREMENTS:
- Implement a synchronous web crawler using Breadth-First Search (BFS)
- Start from a given URL and discover all reachable URLs
- Use the provided get_urls(url) helper function to fetch links from each page
- Return all discovered URLs as a list

FUNCTION SIGNATURE:
    def crawl_sync(start_url: str, get_urls: Callable[[str], List[str]]) -> List[str]

EXAMPLE:
    url_graph = {
        "http://example.com": ["http://example.com/a", "http://example.com/b"],
        "http://example.com/a": ["http://example.com/c"],
        "http://example.com/b": [],
        "http://example.com/c": []
    }

    result = crawl_sync("http://example.com", get_urls)
    # Returns: ["http://example.com", "http://example.com/a", "http://example.com/b", "http://example.com/c"]
    # (order may vary but should contain all URLs)
"""

def crawl_sync(start_url: str, get_urls: Callable[[str], List[str]]) -> List[str]:
    """
    PART 1: Implement synchronous BFS web crawler here.

    Args:
        start_url: The starting URL for the crawl
        get_urls: Helper function that returns list of URLs found on a page

    Returns:
        List of all discovered URLs
    """
    # TODO: Implement your solution here
    
    q = deque()
    q.append(start_url)
    seen = set()

    while q:
        curr = q.popleft()
        seen.add(curr)

        urls = get_urls(curr)

        for url in urls:
            if url not in seen:
                # we need to explore this page
                q.append(url)

    return list(seen)





# =============================================================================
# PART 2: SAME-DOMAIN FILTERING (25 points)
# Time suggestion: 20 minutes
# =============================================================================
"""
REQUIREMENTS:
- Extend your crawler to only follow URLs within the same domain
- Use urllib.parse.urlparse to extract and compare domains
- A URL is "same domain" if its netloc (network location) matches the start URL's netloc
- Still use BFS traversal

FUNCTION SIGNATURE:
    def crawl_same_domain(start_url: str, get_urls: Callable[[str], List[str]]) -> List[str]

EXAMPLE:
    url_graph = {
        "http://example.com": ["http://example.com/a", "http://other.com/x"],
        "http://example.com/a": ["http://example.com/b"],
        "http://other.com/x": ["http://other.com/y"]
    }

    result = crawl_same_domain("http://example.com", get_urls)
    # Returns: ["http://example.com", "http://example.com/a", "http://example.com/b"]
    # Note: http://other.com URLs are excluded
"""

def crawl_same_domain(start_url: str, get_urls: Callable[[str], List[str]]) -> List[str]:
    """
    PART 2: Implement same-domain BFS web crawler here.

    Args:
        start_url: The starting URL for the crawl
        get_urls: Helper function that returns list of URLs found on a page

    Returns:
        List of all discovered URLs within the same domain
    """
    # TODO: Implement your solution here
    
    q = deque()
    q.append(start_url)
    seen = set()
    domain = urlparse(start_url).netloc

    while q:
        curr = q.popleft()
        seen.add(curr)

        urls = get_urls(curr)

        for url in urls:
            u = urlparse(url).netloc
            if url not in seen and u == domain:
                # we need to explore this page
                q.append(url)
                
    return list(seen)


# =============================================================================
# PART 3: MULTI-THREADED CRAWLER WITH ThreadPoolExecutor (30 points)
# Time suggestion: 25 minutes
# =============================================================================
"""
REQUIREMENTS:
- Implement a multi-threaded version using ThreadPoolExecutor
- Still filter by same domain
- Use thread-safe data structures (locks, thread-safe collections)
- Process tasks as they complete (use as_completed or similar)
- max_workers parameter controls thread pool size

FUNCTION SIGNATURE:
    def crawl_threaded(start_url: str, get_urls: Callable[[str], List[str]], max_workers: int = 4) -> List[str]

HINTS:
- Use threading.Lock() to protect shared state
- Consider using concurrent.futures.as_completed() for processing results
- Be careful about race conditions when checking/adding to visited set

FOLLOW-UP DISCUSSION POINTS (be prepared to discuss):
- Why threads instead of processes for this task? (I/O bound vs CPU bound)
- How does the GIL affect this implementation?
- How would you process a task immediately once it's ready?
"""

def crawl_threaded(start_url: str, get_urls: Callable[[str], List[str]], max_workers: int = 4) -> List[str]:
    """
    PART 3: Implement multi-threaded web crawler here.

    Args:
        start_url: The starting URL for the crawl
        get_urls: Helper function that returns list of URLs found on a page
        max_workers: Maximum number of worker threads

    Returns:
        List of all discovered URLs within the same domain
    """
    # TODO: Implement your solution here
    
    q = []
    q.append(start_url)
    seen = set()
    domain = urlparse(start_url).netloc

    def url_helper(url):
        if url in seen:
            return []
        res = []
        seen.add(url)
        urls = get_urls(url) # server is called at multiple instances in threads

        for url in urls:
            u = urlparse(url).netloc
            if url not in seen and u == domain:
                # we need to explore this page
                res.append(url)
        return res

    while q:
        with ThreadPoolExecutor(max_workers) as ex:
            futures = [ex.submit(url_helper, x) for x in q]
            q = []
            
            for fut in as_completed(futures):
                q.extend(fut.result())
                
    return list(seen)


# =============================================================================
# PART 4: POLITENESS POLICY & DUPLICATE DETECTION (20 points)
# Time suggestion: 25 minutes
# =============================================================================
"""
REQUIREMENTS:
- Add rate limiting: minimum delay between requests to same domain
- Add duplicate content detection using content hashing
- The get_urls function now also returns a content hash for duplicate detection
- Track and return statistics about the crawl

FUNCTION SIGNATURE:
    def crawl_polite(
        start_url: str,
        get_urls_with_hash: Callable[[str], tuple[List[str], str]],
        max_workers: int = 4,
        delay_seconds: float = 0.1
    ) -> dict

RETURN FORMAT:
    {
        "urls": List[str],           # All unique URLs discovered
        "duplicate_urls": List[str],  # URLs with duplicate content
        "total_requests": int,        # Total HTTP requests made
        "unique_content_count": int   # Number of unique pages (by content hash)
    }

FOLLOW-UP DISCUSSION POINTS (be prepared to discuss):
- How would you scale this to millions of URLs? (Distributed crawling)
- How would you handle robots.txt?
- What data structures would you use for a distributed URL frontier?
"""

def crawl_polite(
    start_url: str,
    get_urls_with_hash: Callable[[str], tuple],
    max_workers: int = 4,
    delay_seconds: float = 0.1
) -> dict:
    """
    PART 4: Implement polite web crawler with duplicate detection here.

    Args:
        start_url: The starting URL for the crawl
        get_urls_with_hash: Helper that returns (list_of_urls, content_hash)
        max_workers: Maximum number of worker threads
        delay_seconds: Minimum delay between requests to same domain

    Returns:
        Dictionary with crawl results and statistics
    """
    # TODO: Implement your solution here
    pass


# =============================================================================
# REFERENCE SOLUTIONS (HIDDEN - FOR SELF-CHECKING AFTER ATTEMPT)
# =============================================================================
# Uncomment these to check your solutions or if you get stuck.
# Try to solve on your own first!

"""
# SOLUTION PART 1
def crawl_sync_solution(start_url: str, get_urls: Callable[[str], List[str]]) -> List[str]:
    visited = set()
    result = []
    queue = deque([start_url])

    while queue:
        url = queue.popleft()
        if url in visited:
            continue

        visited.add(url)
        result.append(url)

        for next_url in get_urls(url):
            if next_url not in visited:
                queue.append(next_url)

    return result


# SOLUTION PART 2
def crawl_same_domain_solution(start_url: str, get_urls: Callable[[str], List[str]]) -> List[str]:
    start_domain = urlparse(start_url).netloc
    visited = set()
    result = []
    queue = deque([start_url])

    while queue:
        url = queue.popleft()
        if url in visited:
            continue

        visited.add(url)
        result.append(url)

        for next_url in get_urls(url):
            if next_url not in visited and urlparse(next_url).netloc == start_domain:
                queue.append(next_url)

    return result


# SOLUTION PART 3
def crawl_threaded_solution(start_url: str, get_urls: Callable[[str], List[str]], max_workers: int = 4) -> List[str]:
    start_domain = urlparse(start_url).netloc
    visited = set()
    result = []
    lock = threading.Lock()

    def process_url(url):
        links = get_urls(url)
        return url, links

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(process_url, start_url): start_url}
        visited.add(start_url)

        while futures:
            for future in as_completed(futures):
                url, links = future.result()
                del futures[future]

                with lock:
                    result.append(url)

                    for link in links:
                        if link not in visited and urlparse(link).netloc == start_domain:
                            visited.add(link)
                            futures[executor.submit(process_url, link)] = link
                break

    return result


# SOLUTION PART 4
def crawl_polite_solution(
    start_url: str,
    get_urls_with_hash: Callable[[str], tuple],
    max_workers: int = 4,
    delay_seconds: float = 0.1
) -> dict:
    start_domain = urlparse(start_url).netloc
    visited = set()
    result_urls = []
    duplicate_urls = []
    content_hashes = set()
    lock = threading.Lock()
    last_request_time = [0.0]  # Use list for mutable reference

    def process_url(url):
        # Rate limiting
        with lock:
            now = time.time()
            wait_time = delay_seconds - (now - last_request_time[0])
            if wait_time > 0:
                time.sleep(wait_time)
            last_request_time[0] = time.time()

        links, content_hash = get_urls_with_hash(url)
        return url, links, content_hash

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(process_url, start_url): start_url}
        visited.add(start_url)

        while futures:
            for future in as_completed(futures):
                url, links, content_hash = future.result()
                del futures[future]

                with lock:
                    result_urls.append(url)

                    if content_hash in content_hashes:
                        duplicate_urls.append(url)
                    else:
                        content_hashes.add(content_hash)

                    for link in links:
                        if link not in visited and urlparse(link).netloc == start_domain:
                            visited.add(link)
                            futures[executor.submit(process_url, link)] = link
                break

    return {
        "urls": result_urls,
        "duplicate_urls": duplicate_urls,
        "total_requests": len(result_urls),
        "unique_content_count": len(content_hashes)
    }
"""


# =============================================================================
# FOLLOW-UP DISCUSSION QUESTIONS (Review after completing tests)
# =============================================================================
"""
FOLLOW-UP 1: Why multi-threading for this task?
- Web crawling is I/O bound (waiting for network responses)
- Python's GIL doesn't block I/O operations
- Threads are lighter weight than processes for I/O tasks

FOLLOW-UP 2: ThreadPoolExecutor vs manual threading?
- ThreadPoolExecutor provides a clean high-level interface
- Automatic thread lifecycle management
- as_completed() allows processing results as they arrive

FOLLOW-UP 3: How to process tasks as they complete?
- Use concurrent.futures.as_completed()
- Alternatively, use callbacks with add_done_callback()
- For async: use asyncio.as_completed() or asyncio.gather()

FOLLOW-UP 4: Threads vs Processes?
- Threads: Share memory, lighter weight, good for I/O bound
- Processes: Separate memory, bypass GIL, good for CPU bound
- For crawling: Threads are preferred (I/O bound task)

FOLLOW-UP 5: Politeness policies?
- Respect robots.txt
- Rate limiting (requests per second)
- Exponential backoff on errors
- User-Agent identification
- Crawl during off-peak hours

FOLLOW-UP 6: Distributed crawling for millions of URLs?
- URL frontier distributed across machines (consistent hashing)
- Message queue for URL distribution (Kafka, RabbitMQ)
- Separate fetcher and parser services
- Bloom filters for seen URLs (memory efficient)
- Distributed storage (HDFS, S3) for crawled content

FOLLOW-UP 7: Duplicate content detection at scale?
- Content hashing (MD5, SHA-256)
- SimHash for near-duplicate detection
- MinHash for document similarity
- Store hashes in distributed cache (Redis)
- Bloom filters for quick negative lookups
"""
