import time
import uuid
from src.router.request_analyzer import RequestAnalyzer
from src.router.provider_selector import ProviderSelector
from src.cache.exact_match import ExactMatchCache
from src.cache.semantic_cache import SemanticCache
from src.metrics.metrics_collector import MetricsCollector


class IntelligentRouter:
    def __init__(self):
        self.analyzer = RequestAnalyzer()
        self.selector = ProviderSelector()
        self.cache = ExactMatchCache()
        self.semantic_cache = SemanticCache()
        self.metrics = MetricsCollector()

    def process_request(self, prompt: str) -> dict:
        trace = {
            "request_id": str(uuid.uuid4()),
            "prompt": prompt,
            "steps": {}
        }

        start_total = time.time()

        # Step 0A: Check exact cache
        cached_response = self.cache.get(prompt)
        if cached_response:
            trace["steps"]["cache"] = {"hit": True, "type": "exact"}

            self.metrics.record_request(
                provider_name=None,
                latency_ms=0,
                cost=0.0,
                cache_hit=True
            )

            trace["total_duration_ms"] = 0
            return {
                "trace": trace,
                "response": cached_response
            }

        # Step 0B: Check semantic cache
        semantic_response = self.semantic_cache.get(prompt)
        if semantic_response:
            trace["steps"]["cache"] = {"hit": True, "type": "semantic"}

            self.metrics.record_request(
                provider_name=None,
                latency_ms=0,
                cost=0.0,
                cache_hit=True
            )

            trace["total_duration_ms"] = 0
            return {
                "trace": trace,
                "response": semantic_response
            }

        trace["steps"]["cache"] = {"hit": False}

        # Step 1: Analyze request
        start = time.time()
        analysis = self.analyzer.analyze(prompt)
        end = time.time()

        trace["steps"]["analysis"] = {
            "result": analysis,
            "duration_ms": int((end - start) * 1000)
        }

        # Step 2: Get provider chain
        provider_chain = self.selector.get_provider_chain(analysis)

        trace["steps"]["routing"] = {
            "provider_chain": [p.name for p in provider_chain]
        }

        # Step 3: Execute with retry + failover
        response = None
        errors = []
        max_retries = 2  # total attempts = 1 + 2 retries

        for provider in provider_chain:
            for attempt in range(max_retries + 1):
                try:
                    start = time.time()
                    response = provider.generate(prompt)
                    end = time.time()

                    trace["steps"]["execution"] = {
                        "provider": provider.name,
                        "attempt": attempt + 1,
                        "latency_ms": response["latency_ms"],
                        "cost": response["cost"],
                        "duration_ms": int((end - start) * 1000)
                    }
                    break

                except Exception as e:
                    errors.append({
                        "provider": provider.name,
                        "attempt": attempt + 1,
                        "error": str(e)
                    })
                    time.sleep(0.5)

            if response:
                break

        if response is None:
            raise Exception(f"All providers failed: {errors}")

        total_end = time.time()
        trace["total_duration_ms"] = int((total_end - start_total) * 1000)

        # Store in caches
        self.cache.set(prompt, response["text"])
        self.semantic_cache.set(prompt, response["text"])

        # record metrics for provider execution
        exec_data = trace["steps"]["execution"]
        self.metrics.record_request(
            provider_name=exec_data["provider"],
            latency_ms=exec_data["latency_ms"],
            cost=exec_data["cost"],
            cache_hit=False
        )

        return {
            "trace": trace,
            "response": response["text"]
        }
