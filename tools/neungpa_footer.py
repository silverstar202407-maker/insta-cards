"""능파명리 카드뉴스 공통 하단 안내 박스 (2026-12-10 지정: 앞으로 모든 능파명리 카드뉴스 내용 장 하단에, 포인트컬러 박스 + 흰 글씨)."""
FOOT_TEXT = '댓글에 생년월일시와 고민을 남겨주시면 짧게 사주풀이 합니다'
def foot(L):
    return (f'<div style="flex:none;margin:10px 18px 14px;height:70px;border-radius:12px;background:{L};color:#fff;'
            f'display:flex;align-items:center;justify-content:center;font-size:31px;font-weight:800;letter-spacing:-1px;white-space:nowrap">{FOOT_TEXT}</div>')
