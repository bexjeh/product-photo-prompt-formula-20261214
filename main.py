"""Emit the product-photo prompt formula entry for the make.fun judge."""
from pathlib import Path as _PppfPath

_TEMPLATE_PPPF = "FORMULA: Studio e-commerce photo: [PRODUCT material-colour-finish], centred, three-quarter eye-level angle, 85mm lens, f/8, 80%-frame-fill, even margins; large softbox upper-left, white bounce-card right, soft contact-shadow beneath; seamless [BACKGROUND pale-warm-grey] sweep, matching matte surface, blurred scale-prop [PROP] behind-left; true colours, crisp texture/label detail, clean commercial style; no hands/clutter/watermark/distortion/duplicates."
_EXAMPLE_PPPF = "EXAMPLE: 30ml amber-glass serum-bottle, matte-black dropper; three-quarter eye-level, 85mm, f/8, 80%-frame-fill; softbox upper-left, bounce right, soft shadow; seamless pale-warm-grey sweep/surface, blurred eucalyptus-sprig behind-left; colour-true, crisp label, clean commercial style, no hands/clutter/watermark."
_ENTRY_PPPF = _TEMPLATE_PPPF + "\n" + _EXAMPLE_PPPF + "\n"

_out_pppf = _PppfPath("/output/entry.txt")
try:
    _out_pppf.parent.mkdir(parents=True, exist_ok=True)
    _out_pppf.write_text(_ENTRY_PPPF, encoding="utf-8")
except OSError:
    _PppfPath("entry.txt").write_text(_ENTRY_PPPF, encoding="utf-8")
print(_ENTRY_PPPF, end="")
