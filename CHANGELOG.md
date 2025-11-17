# Changelog

## [1.0.0] - 2025-11-16

Initial release

### Features
- GUI configuration through Home Assistant UI
- Configurable update interval (1-1440 minutes, default: 5 minutes)
- Four sensors: Current session (5-hour), All models (weekly), Opus only (weekly), Status
- Lightweight implementation using `cloudscraper` (bypasses Cloudflare without browser)
- Automatic organization detection
- Reset time tracking in sensor attributes
- Options flow for reconfiguration without re-adding integration
