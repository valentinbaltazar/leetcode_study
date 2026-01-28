"""
=============================================================================
WEB CRAWLER TESTS
=============================================================================

Unit tests for the web crawler implementations.

TO RUN ALL TESTS:
    python test_web_crawler.py

TO RUN SPECIFIC PART:
    python -m unittest test_web_crawler.TestPart1
    python -m unittest test_web_crawler.TestPart2
    python -m unittest test_web_crawler.TestPart3
    python -m unittest test_web_crawler.TestPart4
"""

import unittest
import time
import threading

from web_crawler import (
    MockWebServer,
    crawl_sync,
    crawl_same_domain,
    crawl_threaded,
    crawl_polite,
)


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
