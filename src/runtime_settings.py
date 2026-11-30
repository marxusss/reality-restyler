import os

RESOLUTIONS = (512, 640, 768, 896, 1024)
DIGITAL_ZOOM_LEVELS = (1, 8, 16, 24, 32, 64)
UPSCALER_IDS = ("compact2x", "spanv2x4")
DEFAULT_UPSCALER = os.environ.get("REALITY_RESTYLE_UPSCALER_ID", "spanv2x4")
if DEFAULT_UPSCALER not in UPSCALER_IDS:
    raise RuntimeError("The configured upscaler is not supported.")
PROMPT_TOKEN_LIMIT = 512
DEFAULT_SETTINGS = {
    "prompt": "",
    "steps": 4,
    "resolution": 512,
    "upscale": True,
    "upscaler": DEFAULT_UPSCALER,
    "rotation": 0,
    "digital_zoom": 1,
    "upscale_only": False,
}

def normalize_settings(raw, previous=None):
    source = dict(DEFAULT_SETTINGS if previous is None else previous)
    if not isinstance(raw, dict):
        raise ValueError("Settings must be an object.")
    allowed = set(DEFAULT_SETTINGS) - {"upscaler"}
    unknown = set(raw) - allowed
    if unknown:
        raise ValueError("Unknown setting.")
    source.update(raw)
    prompt = source.get("prompt")
    if not isinstance(prompt, str) or len(prompt) > 2000:
        raise ValueError("Prompt must be text under 2000 characters.")
    steps = source.get("steps")
    if isinstance(steps, bool) or not isinstance(steps, int) or not 1 <= steps <= 4:
        raise ValueError("Steps must be between 1 and 4.")
    resolution = source.get("resolution")
    if type(resolution) is not int or resolution not in RESOLUTIONS:
        raise ValueError("Resolution is not supported.")
    upscale = source.get("upscale")
    if not isinstance(upscale, bool):
        raise ValueError("Upscale must be a boolean.")
    upscaler = DEFAULT_UPSCALER
    rotation = source.get("rotation")
    if type(rotation) is not int or rotation not in (0, 90, 180, 270):
        raise ValueError("Rotation must be 0, 90, 180, or 270.")
    digital_zoom = source.get("digital_zoom", 1)
    if type(digital_zoom) is not int or digital_zoom not in DIGITAL_ZOOM_LEVELS:
        raise ValueError("Digital zoom is not supported.")
    upscale_only = source.get("upscale_only", False)
    if not isinstance(upscale_only, bool):
        raise ValueError("Upscale-only mode must be a boolean.")
    if upscale_only and not upscale:
        raise ValueError("Upscale-only mode requires upscaling.")
    return {
        "prompt": prompt,
        "steps": steps,
        "resolution": int(resolution),
        "upscale": upscale,
        "upscaler": upscaler,
        "rotation": rotation,
        "digital_zoom": digital_zoom,
        "upscale_only": upscale_only,
    }

