
# The menu order matches the cases in the filter-selection loop below.
# Each entry: (min_val, max_val, default_val, is_int, num_steps) or None if no factor is needed.
FILTER_CONFIG = {
    "Grayscale":  None,
    "Brightness": (0.0, 2.0, 1.0, False, 200),
    "Posterize":  (2, 16, 4, True, 14),
    "Contrast":   (0.0, 3.0, 1.0, False, 300),
    "Saturation": (0.0, 3.0, 1.0, False, 300),
    "Pixelate":   (2, 50, 10, True, 48),
    "Blur":       (1, 10, 2, True, 9),
    "Sharpness":   (0.0, 3.0, 1.0, False, 300),
    "Sepia":       None,
    "Threshold":   (0, 255, 128, True, 255),
    "Edge_detect": (0.0, 3.0, 1.0, False, 300),
    "Vignette":    (0.0, 3.0, 1.0, False, 100),
}


# Automatically derived from FILTER_CONFIG so you only ever edit values in one place.
FILTER_LIST = list(FILTER_CONFIG.keys())
BRIGHTNESS_FACTOR_RANGE = FILTER_CONFIG["Brightness"][:2]
POSTERIZE_LEVEL_RANGE   = FILTER_CONFIG["Posterize"][:2]
CONTRAST_FACTOR_RANGE   = FILTER_CONFIG["Contrast"][:2]
SATURATION_FACTOR_RANGE = FILTER_CONFIG["Saturation"][:2]
PIXELATION_FACTOR_RANGE = FILTER_CONFIG["Pixelate"][:2]
BLUR_FACTOR_RANGE       = FILTER_CONFIG["Blur"][:2]
SHARPNESS_FACTOR_RANGE  = FILTER_CONFIG["Sharpness"][:2]
THRESHOLD_FACTOR_RANGE  = FILTER_CONFIG["Threshold"][:2]
EDGE_DETECT_FACTOR_RANGE = FILTER_CONFIG["Edge_detect"][:2]
VIGNETTE_FACTOR_RANGE    = FILTER_CONFIG["Vignette"][:2] 
