"""도요명리 띠 자수 패치 배지 (tools/doyo_badges/*.png, 360x360 투명 PNG)."""
import os, base64
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "doyo_badges")
_Z = "자축인묘진사오미신유술해"
_R = ["ja","chuk","in","myo","jin","sa","o","mi","sin","yu","sul","hae"]
_C = {}
def uri(z):
    if z not in _C:
        i = _Z.index(z)
        with open(os.path.join(_D, f"{i:02d}_{_R[i]}.png"), "rb") as f:
            _C[z] = "data:image/png;base64," + base64.b64encode(f.read()).decode()
    return _C[z]
def html(z, cls="bd"):
    return f"<div class='{cls}'><img src='{uri(z)}' alt=''></div>"
