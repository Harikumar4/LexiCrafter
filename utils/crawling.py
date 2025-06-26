import os
import asyncio
import requests
from urllib.parse import urlparse, urljoin
from googlesearch import search
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
from crawl4ai.models import MarkdownGenerationResult

OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "output"))
os.makedirs(OUTPUT_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0"}
UNWANTED_DOMAINS = ["youtube.com", "youtu.be", "vimeo.com", ".pdf", ".doc", ".docx", ".mp4", ".mov"]

def is_article_url(url: str) -> bool:
    return not any(domain in url.lower() for domain in UNWANTED_DOMAINS)

def is_crawlable(url):
    try:
        parsed = urlparse(url)
        base_url = f"{parsed.scheme}://{parsed.netloc}"
        robots_url = urljoin(base_url, "/robots.txt")
        response = requests.get(robots_url, headers=HEADERS, timeout=5)
        if response.status_code != 200:
            return True
        lines = response.text.lower().splitlines()
        for i, line in enumerate(lines):
            if line.startswith("user-agent: *"):
                j = i + 1
                while j < len(lines) and not lines[j].startswith("user-agent"):
                    if lines[j].startswith("disallow:"):
                        rule = lines[j].split(":")[1].strip()
                        if rule == "/" or urlparse(url).path.startswith(rule):
                            return False
                    j += 1
        return True
    except:
        return False

def get_top_crawlable_sites(query, needed=10):
    found = []
    tried = set()
    for url in search(query, num_results=50):
        if url not in tried:
            tried.add(url)
            if is_article_url(url) and is_crawlable(url):
                found.append(url)
                print(f"[+]{len(found)} Allowed: {url}")
            else:
                print(f"[-] Skipped: {url}")
            if len(found) >= needed:
                break
    return found

async def crawl_and_save_batch(urls, batch_size=5):
    browser_config = BrowserConfig(headless=True)
    crawl_config = CrawlerRunConfig(cache_mode=CacheMode.BYPASS, check_robots_txt=True)

    async with AsyncWebCrawler(config=browser_config) as crawler:
        for i in range(0, len(urls), batch_size):
            batch = urls[i:i + batch_size]
            tasks = [
                crawler.arun(url=url, config=crawl_config, session_id=f"session_{i + j}")
                for j, url in enumerate(batch)
            ]
            results = await asyncio.gather(*tasks, return_exceptions=True)

            for url, result in zip(batch, results):
                if isinstance(result, Exception) or not result.success:
                    print(f"[✗] Failed: {url}")
                    continue

                markdown = ""
                if isinstance(result.markdown, MarkdownGenerationResult):
                    markdown = result.markdown.raw_markdown or ""
                elif isinstance(result.markdown, str):
                    markdown = result.markdown
                elif result.extracted_content:
                    markdown = result.extracted_content

                if markdown:
                    filename = os.path.join(OUTPUT_DIR, f"{urlparse(url).netloc.replace('.', '_')}_{i}.md")
                    try:
                        with open(filename, "w", encoding="utf-8") as f:
                            f.write(markdown)
                        print(f"[✓] Saved: {filename}")
                    except Exception as e:
                        print(f"[✗] Save error {url}: {e}")

