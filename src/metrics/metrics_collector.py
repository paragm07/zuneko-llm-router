class MetricsCollector:
    def __init__(self):
        self.total_requests = 0
        self.cache_hits = 0
        self.total_cost = 0.0
        self.total_latency = 0
        self.provider_usage = {}

    def record_request(self, provider_name: str, latency_ms: int, cost: float, cache_hit: bool):
        self.total_requests += 1

        if cache_hit:
            self.cache_hits += 1

        self.total_cost += cost
        self.total_latency += latency_ms

        if provider_name:
            if provider_name not in self.provider_usage:
                self.provider_usage[provider_name] = 0
            self.provider_usage[provider_name] += 1

    def get_metrics(self):
        avg_latency = (
            self.total_latency / self.total_requests
            if self.total_requests > 0 else 0
        )

        cache_hit_rate = (
            self.cache_hits / self.total_requests
            if self.total_requests > 0 else 0
        )

        return {
            "total_requests": self.total_requests,
            "cache_hits": self.cache_hits,
            "cache_hit_rate": round(cache_hit_rate, 2),
            "total_cost": round(self.total_cost, 4),
            "average_latency_ms": int(avg_latency),
            "provider_usage": self.provider_usage
        }
