# Core Web Vitals Targets

| Metric | Good | Common Cause | First Fix |
|---|---|---|---|
| **LCP** (loading) | `<= 2.5s` | Unoptimized hero image / slow TTFB | Priority image, SSR/ISR, cut blocking scripts |
| **INP** (interactivity) | `<= 200ms` | Heavy main-thread JS on click | Code-split, defer work, reduce re-renders |
| **CLS** (layout stability) | `<= 0.1` | Missing image sizes / late banners | Reserve dimensions, `font-display: swap` |
