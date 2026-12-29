export async function fetchWithRetry(
  url: string,
  init: RequestInit,
  opts = { maxAttempts: 4, baseDelayMs: 250, timeoutMs: 8000 }
): Promise<Response> {
  const method = (init.method ?? 'GET').toUpperCase();
  const hasIdempotencyKey = new Headers(init.headers).has('Idempotency-Key');
  const safeToRetry = method === 'GET' || method === 'HEAD' || hasIdempotencyKey;

  for (let attempt = 1; attempt <= opts.maxAttempts; attempt++) {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), opts.timeoutMs);
    try {
      const res = await fetch(url, { ...init, signal: ctrl.signal });
      clearTimeout(timer);
      const retryable = [429, 502, 503, 504].includes(res.status);
      if (!retryable || !safeToRetry || attempt === opts.maxAttempts) return res;

      const retryAfterSec = Number(res.headers.get('Retry-After'));
      const delayMs = Number.isFinite(retryAfterSec) && retryAfterSec > 0
        ? retryAfterSec * 1000
        : Math.random() * opts.baseDelayMs * Math.pow(2, attempt - 1);
      await new Promise((r) => setTimeout(r, delayMs));
    } catch (err) {
      clearTimeout(timer);
      if (!safeToRetry || attempt === opts.maxAttempts) throw err;
      await new Promise((r) => setTimeout(r, Math.random() * opts.baseDelayMs * Math.pow(2, attempt - 1)));
    }
  }
  throw new Error('Retry loop exhausted');
}
