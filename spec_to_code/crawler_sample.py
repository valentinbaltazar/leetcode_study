"""
=============================================================================
WEB CRAWLER CODING PRACTICE TEST
=============================================================================
Time Limit: 90 minutes

This practice test simulates a real coding screening for a SWE role.
Complete each part in order - tests build upon previous implementations.

INSTRUCTIONS:
1. Read each part's requirements carefully
2. Implement your solution in the designated area
3. Run the tests for that part to verify your solution
4. Move to the next part only after passing all tests

TO RUN TESTS:
    python web_crawler_practice_test.py

TO RUN SPECIFIC PART:
    python -m unittest web_crawler_practice_test.TestPart1
    python -m unittest web_crawler_practice_test.TestPart2
    python -m unittest web_crawler_practice_test.TestPart3
    python -m unittest web_crawler_practice_test.TestPart4

=============================================================================
"""

import unittest
import time
import threading
from collections import deque
from urllib.parse import urlparse
from typing import List, Set, Dict, Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from unittest.mock import patch, MagicMock


# =============================================================================
# HELPER FUNCTION (PROVIDED BY INTERVIEWER - DO NOT MODIFY)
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
    pass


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
    pass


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
    pass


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
# TEST CASES
# =============================================================================

class TestPart1(unittest.TestCase):
    """Tests for Part 1: Synchronous BFS Crawler"""
    
    def test_basic_crawl(self):
        """Test basic crawling from example in problem statement."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://example.com/b"],
            "http://example.com/a": [],
            "http://example.com/b": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_sync("http://example.com", server.get_urls)
        
        expected = {"http://example.com", "http://example.com/a", "http://example.com/b"}
        self.assertEqual(set(result), expected)
    
    def test_deeper_graph(self):
        """Test crawling a deeper URL graph."""
        url_graph = {
            "http://example.com": ["http://example.com/a"],
            "http://example.com/a": ["http://example.com/b"],
            "http://example.com/b": ["http://example.com/c"],
            "http://example.com/c": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_sync("http://example.com", server.get_urls)
        
        expected = {
            "http://example.com", 
            "http://example.com/a", 
            "http://example.com/b", 
            "http://example.com/c"
        }
        self.assertEqual(set(result), expected)
    
    def test_circular_links(self):
        """Test handling of circular references (prevents infinite loops)."""
        url_graph = {
            "http://example.com": ["http://example.com/a"],
            "http://example.com/a": ["http://example.com/b"],
            "http://example.com/b": ["http://example.com"]  # Circular!
        }
        server = MockWebServer(url_graph)
        
        result = crawl_sync("http://example.com", server.get_urls)
        
        expected = {"http://example.com", "http://example.com/a", "http://example.com/b"}
        self.assertEqual(set(result), expected)
        # Should not have made more than 3 requests (no infinite loop)
        self.assertEqual(server.request_count, 3)
    
    def test_single_url(self):
        """Test crawling a single URL with no outbound links."""
        url_graph = {
            "http://example.com": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_sync("http://example.com", server.get_urls)
        
        self.assertEqual(result, ["http://example.com"])
    
    def test_branching_graph(self):
        """Test crawling a branching URL structure."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://example.com/b"],
            "http://example.com/a": ["http://example.com/a1", "http://example.com/a2"],
            "http://example.com/b": ["http://example.com/b1"],
            "http://example.com/a1": [],
            "http://example.com/a2": [],
            "http://example.com/b1": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_sync("http://example.com", server.get_urls)
        
        expected = {
            "http://example.com", 
            "http://example.com/a", "http://example.com/b",
            "http://example.com/a1", "http://example.com/a2", "http://example.com/b1"
        }
        self.assertEqual(set(result), expected)


class TestPart2(unittest.TestCase):
    """Tests for Part 2: Same-Domain Filtering"""
    
    def test_filters_external_domains(self):
        """Test that external domains are filtered out."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://other.com/x"],
            "http://example.com/a": ["http://example.com/b"],
            "http://other.com/x": ["http://other.com/y"],
            "http://example.com/b": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_same_domain("http://example.com", server.get_urls)
        
        expected = {"http://example.com", "http://example.com/a", "http://example.com/b"}
        self.assertEqual(set(result), expected)
        # Should not have crawled other.com
        self.assertNotIn("http://other.com/x", result)
    
    def test_subdomain_handling(self):
        """Test that subdomains are treated as different domains."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://sub.example.com/x"],
            "http://example.com/a": [],
            "http://sub.example.com/x": ["http://sub.example.com/y"]
        }
        server = MockWebServer(url_graph)
        
        result = crawl_same_domain("http://example.com", server.get_urls)
        
        # Subdomains should be excluded (different netloc)
        expected = {"http://example.com", "http://example.com/a"}
        self.assertEqual(set(result), expected)
    
    def test_https_same_domain(self):
        """Test that protocol differences are handled (http vs https are same domain)."""
        url_graph = {
            "https://example.com": ["https://example.com/a", "https://example.com/b"],
            "https://example.com/a": [],
            "https://example.com/b": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_same_domain("https://example.com", server.get_urls)
        
        expected = {"https://example.com", "https://example.com/a", "https://example.com/b"}
        self.assertEqual(set(result), expected)
    
    def test_multiple_external_domains(self):
        """Test filtering with multiple external domains."""
        url_graph = {
            "http://mysite.com": [
                "http://mysite.com/about",
                "http://google.com",
                "http://facebook.com",
                "http://mysite.com/contact"
            ],
            "http://mysite.com/about": ["http://twitter.com", "http://mysite.com/team"],
            "http://mysite.com/contact": [],
            "http://mysite.com/team": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_same_domain("http://mysite.com", server.get_urls)
        
        expected = {
            "http://mysite.com", 
            "http://mysite.com/about", 
            "http://mysite.com/contact",
            "http://mysite.com/team"
        }
        self.assertEqual(set(result), expected)
    
    def test_port_handling(self):
        """Test that different ports are treated as different domains."""
        url_graph = {
            "http://example.com:8080": ["http://example.com:8080/a", "http://example.com/b"],
            "http://example.com:8080/a": [],
            "http://example.com/b": []  # Different port (default 80)
        }
        server = MockWebServer(url_graph)
        
        result = crawl_same_domain("http://example.com:8080", server.get_urls)
        
        # Only URLs with same port should be included
        expected = {"http://example.com:8080", "http://example.com:8080/a"}
        self.assertEqual(set(result), expected)


class TestPart3(unittest.TestCase):
    """Tests for Part 3: Multi-threaded Crawler"""
    
    def test_correctness_same_as_sync(self):
        """Test that threaded version produces same results as sync version."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://example.com/b"],
            "http://example.com/a": ["http://example.com/c"],
            "http://example.com/b": ["http://example.com/d"],
            "http://example.com/c": [],
            "http://example.com/d": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_threaded("http://example.com", server.get_urls, max_workers=4)
        
        expected = {
            "http://example.com",
            "http://example.com/a", "http://example.com/b",
            "http://example.com/c", "http://example.com/d"
        }
        self.assertEqual(set(result), expected)
    
    def test_still_filters_domains(self):
        """Test that domain filtering still works in threaded version."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://other.com/x"],
            "http://example.com/a": [],
            "http://other.com/x": []
        }
        server = MockWebServer(url_graph)
        
        result = crawl_threaded("http://example.com", server.get_urls, max_workers=2)
        
        expected = {"http://example.com", "http://example.com/a"}
        self.assertEqual(set(result), expected)
    
    def test_handles_circular_references(self):
        """Test thread safety with circular references."""
        url_graph = {
            "http://example.com": ["http://example.com/a", "http://example.com/b"],
            "http://example.com/a": ["http://example.com/b", "http://example.com"],
            "http://example.com/b": ["http://example.com/a", "http://example.com"]
        }
        server = MockWebServer(url_graph)
        
        result = crawl_threaded("http://example.com", server.get_urls, max_workers=4)
        
        expected = {"http://example.com", "http://example.com/a", "http://example.com/b"}
        self.assertEqual(set(result), expected)
        # Should only make 3 requests total (no duplicates due to thread safety)
        self.assertEqual(server.request_count, 3)
    
    def test_performance_improvement(self):
        """Test that threaded version is faster than sync for I/O bound work."""
        # Create a wide graph that benefits from parallelism
        url_graph = {
            "http://example.com": [f"http://example.com/{i}" for i in range(8)]
        }
        for i in range(8):
            url_graph[f"http://example.com/{i}"] = []
        
        # Add simulated latency
        server = MockWebServer(url_graph, latency=0.05)
        
        start = time.time()
        result = crawl_threaded("http://example.com", server.get_urls, max_workers=4)
        threaded_time = time.time() - start
        
        # Verify correctness
        self.assertEqual(len(result), 9)  # Start URL + 8 children
        
        # Threaded should complete faster than sequential would
        # Sequential would take ~0.45s (9 * 0.05s), threaded should be ~0.15s or less
        self.assertLess(threaded_time, 0.35, 
            f"Threaded version took {threaded_time:.2f}s, expected < 0.35s")
    
    def test_large_graph(self):
        """Test handling of larger URL graphs."""
        # Create a graph with 50 URLs
        url_graph = {"http://example.com": []}
        for i in range(10):
            parent = f"http://example.com/level1/{i}"
            url_graph["http://example.com"].append(parent)
            url_graph[parent] = []
            for j in range(4):
                child = f"http://example.com/level1/{i}/level2/{j}"
                url_graph[parent].append(child)
                url_graph[child] = []
        
        server = MockWebServer(url_graph)
        
        result = crawl_threaded("http://example.com", server.get_urls, max_workers=8)
        
        # 1 root + 10 level1 + 40 level2 = 51 URLs
        self.assertEqual(len(set(result)), 51)


class TestPart4(unittest.TestCase):
    """Tests for Part 4: Politeness Policy & Duplicate Detection"""
    
    def setUp(self):
        """Set up test fixtures."""
        self.url_graph_with_hash = {
            "http://example.com": (["http://example.com/a", "http://example.com/b"], "hash1"),
            "http://example.com/a": (["http://example.com/c"], "hash2"),
            "http://example.com/b": ([], "hash3"),
            "http://example.com/c": ([], "hash2"),  # Same content as /a (duplicate!)
        }
    
    def create_hash_server(self, url_graph_with_hash, latency=0.0):
        """Create a server that returns content hashes."""
        class HashServer(MockWebServer):
            def __init__(self, graph, latency):
                super().__init__({}, latency)
                self.hash_graph = graph
            
            def get_urls_with_hash(self, url):
                if self.latency > 0:
                    time.sleep(self.latency)
                with self.lock:
                    self.request_count += 1
                    self.request_times.append(time.time())
                return self.hash_graph.get(url, ([], "empty"))
        
        return HashServer(url_graph_with_hash, latency)
    
    def test_detects_duplicates(self):
        """Test that duplicate content is detected via hashing."""
        server = self.create_hash_server(self.url_graph_with_hash)
        
        result = crawl_polite(
            "http://example.com", 
            server.get_urls_with_hash,
            max_workers=2,
            delay_seconds=0.0
        )
        
        # Should find all URLs
        expected_urls = {
            "http://example.com", "http://example.com/a", 
            "http://example.com/b", "http://example.com/c"
        }
        self.assertEqual(set(result["urls"]), expected_urls)
        
        # Should detect /c as duplicate of /a
        self.assertIn("http://example.com/c", result["duplicate_urls"])
        
        # Should have 3 unique content hashes (hash1, hash2, hash3)
        self.assertEqual(result["unique_content_count"], 3)
    
    def test_rate_limiting(self):
        """Test that rate limiting enforces delays between requests."""
        url_graph = {
            "http://example.com": ([f"http://example.com/{i}" for i in range(4)], "h0"),
        }
        for i in range(4):
            url_graph[f"http://example.com/{i}"] = ([], f"h{i+1}")
        
        server = self.create_hash_server(url_graph)
        delay = 0.05  # 50ms delay
        
        start = time.time()
        result = crawl_polite(
            "http://example.com",
            server.get_urls_with_hash,
            max_workers=4,
            delay_seconds=delay
        )
        elapsed = time.time() - start
        
        # With 5 requests and 50ms delay, should take at least 200ms
        # (first request is immediate, then 4 more with delays)
        min_expected = delay * 4
        self.assertGreaterEqual(elapsed, min_expected * 0.8,  # Allow 20% tolerance
            f"Elapsed {elapsed:.3f}s, expected >= {min_expected:.3f}s")
    
    def test_returns_statistics(self):
        """Test that correct statistics are returned."""
        server = self.create_hash_server(self.url_graph_with_hash)
        
        result = crawl_polite(
            "http://example.com",
            server.get_urls_with_hash,
            max_workers=2,
            delay_seconds=0.0
        )
        
        # Check all required fields are present
        self.assertIn("urls", result)
        self.assertIn("duplicate_urls", result)
        self.assertIn("total_requests", result)
        self.assertIn("unique_content_count", result)
        
        # Check statistics values
        self.assertEqual(result["total_requests"], 4)
        self.assertEqual(len(result["urls"]), 4)
    
    def test_still_filters_domains(self):
        """Test that domain filtering still works with politeness."""
        url_graph = {
            "http://example.com": (["http://example.com/a", "http://other.com"], "h1"),
            "http://example.com/a": ([], "h2"),
            "http://other.com": ([], "h3")
        }
        server = self.create_hash_server(url_graph)
        
        result = crawl_polite(
            "http://example.com",
            server.get_urls_with_hash,
            max_workers=2,
            delay_seconds=0.0
        )
        
        expected = {"http://example.com", "http://example.com/a"}
        self.assertEqual(set(result["urls"]), expected)
    
    def test_multiple_duplicates(self):
        """Test detection of multiple duplicate pages."""
        url_graph = {
            "http://example.com": (["http://example.com/a", "http://example.com/b", 
                                    "http://example.com/c", "http://example.com/d"], "unique1"),
            "http://example.com/a": ([], "duplicate_hash"),
            "http://example.com/b": ([], "duplicate_hash"),  # Duplicate of /a
            "http://example.com/c": ([], "duplicate_hash"),  # Duplicate of /a
            "http://example.com/d": ([], "unique2"),
        }
        server = self.create_hash_server(url_graph)
        
        result = crawl_polite(
            "http://example.com",
            server.get_urls_with_hash,
            max_workers=4,
            delay_seconds=0.0
        )
        
        # Should have 5 URLs total
        self.assertEqual(len(result["urls"]), 5)
        
        # Should detect 2 duplicates (first occurrence of duplicate_hash is not a duplicate)
        self.assertEqual(len(result["duplicate_urls"]), 2)
        
        # Should have 3 unique hashes: unique1, duplicate_hash, unique2
        self.assertEqual(result["unique_content_count"], 3)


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


if __name__ == "__main__":
    print("=" * 70)
    print("WEB CRAWLER PRACTICE TEST")
    print("=" * 70)
    print("\nTime Limit: 90 minutes")
    print("\nRunning all tests...\n")
    
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add tests in order
    suite.addTests(loader.loadTestsFromTestCase(TestPart1))
    suite.addTests(loader.loadTestsFromTestCase(TestPart2))
    suite.addTests(loader.loadTestsFromTestCase(TestPart3))
    suite.addTests(loader.loadTestsFromTestCase(TestPart4))
    
    # Run with verbosity
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    total = result.testsRun
    failures = len(result.failures) + len(result.errors)
    passed = total - failures
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! Great job!")
    else:
        print(f"\n⚠️  {failures} test(s) failed. Keep working on it!")