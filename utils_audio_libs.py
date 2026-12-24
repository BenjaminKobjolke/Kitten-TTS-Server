"""Optional audio libraries and flags telling whether they are installed."""

import logging

logger = logging.getLogger("utils")

# Optional import for librosa (for audio resampling, e.g., Opus encoding and time
# stretching)
try:
    import librosa

    LIBROSA_AVAILABLE = True
    logger.info(
        "Librosa library found and will be used for audio resampling and time "
        "stretching."
    )
except ImportError:
    librosa = None
    LIBROSA_AVAILABLE = False
    logger.warning(
        "Librosa library not found. Advanced audio resampling features (e.g., for Opus "
        "encoding) and pitch-preserving speed adjustment will be limited. Speed "
        "adjustment will fall back to basic method if enabled."
    )

# Optional import for Parselmouth (for unvoiced segment detection)
try:
    import parselmouth

    PARSELMOUTH_AVAILABLE = True
    logger.info(
        "Parselmouth library found and will be used for unvoiced segment removal if "
        "enabled."
    )
except ImportError:
    parselmouth = None
    PARSELMOUTH_AVAILABLE = False
    logger.warning(
        "Parselmouth library not found. Unvoiced segment removal feature will be "
        "disabled."
    )
