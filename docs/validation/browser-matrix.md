# Real-browser acceptance matrix

Completed at `2026-10-30T05:20:25Z` with Google Chrome `156.0.8078.74`. This matrix supplements the in-process tests and composed-page Hallmark lint; it does not reuse the retired research browser.

## Boundary proof

Each run used a newly created profile under the ignored `.ua/tmp/` directory and a Chrome process started by this task. Before the first application navigation, the check matched the process command to that unique profile and remote-debugging port and confirmed that its only page was `about:blank`.

The browser was started inside a deny-first macOS sandbox that denied `network*` and allowed only loopback TCP plus local Unix-domain sockets. Chrome also used a closed loopback proxy at `127.0.0.1:9` and resolver rules that rejected non-loopback hosts. The application and debugging ports were checked as unused before task-owned listeners started. No existing service was stopped.

Before browser navigation, `/api/health` returned the exact synthetic-local identity and the `X-Loss-Desk-Data: synthetic-local-only` response header from the task-owned loopback application. No public site or real backend was visited.

## Results

| Area | Browser exercise | Result |
|---|---|---|
| Responsive layout | Claim detail at `320×720`, `390×844`, `768×900`, and `1440×900` | Pass: document width equaled viewport width, no horizontal overflow, navigation and adjuster controls remained available |
| Keyboard and focus | First Tab from the welcome page; Space on the focused evidence disclosure | Pass: skip link received first focus with a 3 px outline; disclosure expanded and focus moved to the first visible field |
| Permission boundary | Policy-service role viewed claim controls and attempted a direct decision POST | Pass: read-only state rendered, decision form was absent, direct request returned `403` |
| Error recovery | Missing policy route | Pass: `Request stopped`, `Policy not found.`, and a recovery link rendered |
| Reduced motion | Browser media preference set to `reduce` | Pass: transitions reduced to 1 ms and smooth scrolling resolved to `auto` |
| No JavaScript | Script execution disabled before loading claim detail | Pass: the evidence form remained visible and usable as the progressive-enhancement fallback |
| Native 200% zoom | Fresh GUI Chrome process received five native macOS Command-Plus inputs targeted to its exact PID | Pass: a `1440` px browser viewport became `720` CSS px, DPR changed from `2` to `4`, `visualViewport.scale` remained `1`, and dashboard/claim detail had no horizontal overflow |

The native zoom check used browser zoom, not CSS transforms or device-emulation scaling.

## Correction found during the matrix

The first run exposed two progressive-enhancement defects: the evidence form was hidden when JavaScript was unavailable, and disclosure focus targeted the hidden CSRF field. The form now starts available, JavaScript conditionally collapses it, and opening it focuses the first non-hidden control. `tests/test_pages.py` protects the no-JavaScript server-rendered fallback.

This is scripted real-browser behavioral and layout evidence, not a claim of human pixel-by-pixel visual review.
