"""
BirdWeatherViz3 Version Information

Version: 2.3.1
"""

__version__ = "2.3.1"
__author__ = "BirdWeatherViz3 Contributors"
__description__ = "Next-generation bird detection visualization platform"
__license__ = "Proprietary"

# Version history
VERSION_HISTORY = {
    "2.3.1": "Temperature-impact chart follows the °C/°F setting",  # 2026-12-07
    "2.3.0": "Analytics rollups for multi-million-detection databases (fixes the 30s Analytics timeout); per-chart loading; new Nocturnal page for bats, owls and nightjars; Dusk Chorus plot; returning and overdue species; searchable species picker; seasonality plot gaps and repeating x-axis; issues #22/#24/#25; dependency refresh (React 19, Tailwind 4, Vite 8, TypeScript 7, plotly 4)",  # 2026-09-10
    "2.2.2": "Hide Sync All button for unauthenticated visitors; auto-sync-on-load skips silently when no token. Backend scheduler keeps data fresh.",  # 2026-04-27
    "2.2.1": "Show running version in the page footer (was hidden behind /system/info only)",  # 2026-04-26
    "2.2.0": "Single source of truth for version (backend/app/version.py drives all); /system/info + /system/update-info endpoints with GitHub release polling; update-available banner with per-version dismiss; schema_version setting seeded on startup; scripts/bump_version.py",  # 2026-04-26
    "2.1.2": "Sync hardening — force_full now auto-resumes past max_pages until BirdWeather returns empty; new detection_day_verification table tracks per-(station,date) sync history with a `verified` flag set after two consistent reads; sync uses 7-consecutive-verified-day stop in normal mode for safer catchup",
    "2.1.1": "Sync fixes — main-page Sync All now sends auth headers (was 401-ing in web mode); incremental sync no longer skips backfilled BirdWeather detections (date-cutoff replaced with consecutive-known-ID catchup window); new 'Re-sync full history' button to recover stations whose data was truncated by the old logic",
    "2.1.0": "Localized common names from eBird multilingual taxonomy (XLSX upload + per-language dropdown), database backup/restore (download + upload SQLite snapshot)",
    "2.0.0": "Native desktop app (pywebview + PyInstaller), timezone dropdown, streaming CSV upload with progress bar, shared sync state",
    "1.3.0": "Advanced Analytics page, JWT authentication, password protection, rate limiting, public deployment via Cloudflare Tunnel, iNat taxon ID lookup/caching",
    "1.2.0": "Streaming sync with progress updates, species stats fix, multi-station support improvements",
    "1.1.1": "eBird URL fix, UI improvements, filter bar enhancements",
    "1.1.0": "Weather integration, Docker deployment, performance optimizations",
    "1.0.0": "Initial release - FastAPI + React architecture with all visualizations"
}


def get_version() -> str:
    """Get the current version string."""
    return __version__


def get_version_info() -> dict:
    """Get comprehensive version information."""
    return {
        "version": __version__,
        "author": __author__,
        "description": __description__,
        "license": __license__
    }
