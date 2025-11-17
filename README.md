# Claude Usage for Home Assistant

Track your Claude.ai usage directly in Home Assistant.

## Features

- GUI configuration through Home Assistant UI
- Configurable update interval (1-1440 minutes, default: 5 minutes)
- Real-time usage tracking for current session, weekly limits, and Opus usage
- Lightweight (~20MB RAM, 2-3 seconds per update)
- Auto-updates at your chosen interval

## Installation

1. Copy `custom_components/claude_usage` to `/config/custom_components/`
2. Restart Home Assistant
3. Go to **Settings** → **Devices & Services** → **+ Add Integration**
4. Search for "Claude Usage"
5. Enter your session key and update interval

### Getting Your Session Key

1. Open [claude.ai](https://claude.ai) and log in
2. Press F12 to open DevTools
3. **Application** → **Cookies** → `https://claude.ai`
4. Copy the `sessionKey` value (starts with `sk-ant-sid01-`)

## Sensors

Creates 4 sensors:

- `sensor.claude_current_session_5_hour` - Current session usage (5-hour window)
- `sensor.claude_all_models_weekly` - All models weekly usage
- `sensor.claude_opus_only_weekly` - Opus-only weekly usage
- `sensor.claude_usage_status` - Overall status (ok/warning/critical)

Each sensor includes a `resets_at` attribute with the reset timestamp.

## Configuration

**Update Interval:** Change anytime via Settings → Devices & Services → Claude Usage → Configure

**Session Key Expired:** Delete and re-add the integration with a new key

## Dashboard

See [`dashboard_example.yaml`](dashboard_example.yaml) for a complete example.

Simple version:

```yaml
type: entities
title: Claude Usage
entities:
  - entity: sensor.claude_current_session_5_hour
    name: Current Session (5-hour)
  - entity: sensor.claude_all_models_weekly
    name: All Models (Weekly)
  - entity: sensor.claude_opus_only_weekly
    name: Opus Only
```

## Troubleshooting

**Integration not appearing:** Check `/config/custom_components/claude_usage/` exists and restart HA

**Invalid auth:** Get a new session key from claude.ai cookies

**Not updating:** Check logs for errors, session key may have expired

## Technical Details

Uses `cloudscraper` to bypass Cloudflare protection. Runs in background at configured interval. Lightweight: ~20MB RAM for 2-3 seconds per update.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Disclaimer

Unofficial integration using Claude.ai's internal API. Not affiliated with Anthropic. Use at your own risk.
