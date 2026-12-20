import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import font_manager as fm
import numpy as np, os

for f in fm.findSystemFonts():
    if 'NotoSansCJK' in f: fm.fontManager.addfont(f)
plt.rcParams['font.family'] = 'Noto Sans CJK KR'
plt.rcParams['axes.unicode_minus'] = False
OUT = '/home/claude/v1211/figs'; os.makedirs(OUT, exist_ok=True)
BLUE, RED, GREEN, PURP = '#2d5aa0', '#c0504d', '#3a8a57', '#7b4fa6'
FILL = {BLUE: '#eef4fb', RED: '#fbf0ef', GREEN: '#eef7f0', PURP: '#f5f0fa'}

def box(ax, x, y, w, h, col, title, lines, ts=17, ls=14.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=0.12', lw=2.6, ec=col, fc=FILL[col]))
    ax.text(x + w / 2, y + h - 0.32, title, ha='center', va='top', fontsize=ts, fontweight='bold', color=col)
    n = len(lines); sp = 0.46
    area_top = y + h - 0.85; area_bot = y + 0.12
    c = (area_top + area_bot) / 2
    for i, l in enumerate(lines):
        yy = c + sp * ((n - 1) / 2 - i)
        ax.text(x + w / 2, yy, l, ha='center', va='center', fontsize=ls, color='#222')

def arrow(ax, x0, y0, x1, y1, col, label=None, lx=None):
    ax.annotate('', xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle='-|>,head_width=0.45,head_length=0.7', lw=3, color=col))
    if label: ax.text(lx if lx else x0 + 0.15, (y0 + y1) / 2, label, fontsize=13, color='#444', va='center')

# ---------- 연구 수행 체계(제1장 그림 다시 그림) ----------
fig, ax = plt.subplots(figsize=(11.5, 10.0), dpi=200); ax.set_xlim(0, 11.5); ax.set_ylim(0, 10.0); ax.axis('off')
box(ax, 2.0, 8.55, 7.5, 1.35, BLUE, '1단계  이론 검토·분석틀 정립', ['선행연구(박성수, 2018) · 비용 항목 체계'])
box(ax, 1.5, 6.45, 8.5, 1.75, BLUE, '2단계  행정자료 수집·연계', ['대검찰청 · 교정본부 · 심평원 · 통계청', '암수 보정 λ = 10'])
box(ax, 0.3, 3.25, 5.3, 2.4, RED, '3단계-A  사회적 비용 추계', ['5개 분야 연간 총액', '1인당 연간 비용', '1인당 생애비용(시나리오 A·B·C)'])
box(ax, 5.9, 3.25, 5.3, 2.4, GREEN, '3단계-B  교정 재활 비용-편익', ['증분비용 ΔC', '3년 내 재복역률 비교·적격 기준 보정', '효과 23.0% · 8.3% · 19.2% · 20%'])
box(ax, 1.25, 0.1, 9.0, 2.3, PURP, '4단계  경제성 평가·정책 제언', ['B/C · NPV (현재가치 4.5%)', '효과 지속: 3년 · 5년 반감 · 평생', '교정 처우 · 출소 연계 · 법제 정비'])
arrow(ax, 5.75, 8.55, 5.75, 8.22, BLUE)
arrow(ax, 2.95, 6.45, 2.95, 5.7, BLUE); arrow(ax, 8.55, 6.45, 8.55, 5.7, BLUE)
arrow(ax, 2.95, 3.25, 2.95, 2.45, RED, '1인당 원단위', 3.1); arrow(ax, 8.55, 3.25, 8.55, 2.45, GREEN, '비용 · 편익', 8.7)
fig.savefig(OUT + '/fig_1_process.png', bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)

# ---------- <그림 2-1> 비용-편익 분석과 시나리오·민감도 분석 구조 ----------
fig, ax = plt.subplots(figsize=(11.5, 8.0), dpi=200); ax.set_xlim(0, 11.5); ax.set_ylim(0, 8.0); ax.axis('off')
box(ax, 0.3, 5.6, 5.3, 2.2, RED, '비용(C)', ['이수자 1인당 증분비용 ΔC', '프로그램 원가 + 치료개입 + 사후관리', '(이수·미이수 공통 비용 제외)'], ls=13.5)
box(ax, 5.9, 5.6, 5.3, 2.2, GREEN, '편익(B)', ['B = e × Σ w(t)C(t)', 'e: 재범 감소 효과 · w(t): 효과 지속', 'C(t): 중독자 1인당 생애비용(t년 차)'], ls=13.5)
box(ax, 2.6, 3.35, 6.3, 1.55, BLUE, '경제성 지표', ['B/C = B ÷ ΔC   ·   NPV = B − ΔC   (현재가치 4.5%)'], ls=14)
box(ax, 0.3, 0.15, 7.0, 2.5, PURP, '시나리오·민감도 분석', ['재범 감소 효과 e: 23.0%(적격 보정) · 8.3%(관측)', '19.2%(국내 문헌) · 20%(국외 메타분석)', '효과 지속: 3년 한정 · 5년 반감 · 평생 유지', '할인율 3% · 4.5% · 5%,  중독 경과 A · B · C'], ls=13.5)
box(ax, 7.6, 0.15, 3.6, 2.5, BLUE, '손익분기 효과', ['B/C = 1이 되는', '최소 효과 e*', 'e* = ΔC ÷ Σ w(t)C(t)'], ls=13.5)
arrow(ax, 2.95, 5.6, 4.0, 4.95, RED); arrow(ax, 8.55, 5.6, 7.5, 4.95, GREEN)
arrow(ax, 4.6, 3.35, 3.8, 2.7, BLUE); arrow(ax, 7.4, 3.35, 8.6, 2.7, BLUE)
fig.savefig(OUT + '/fig_2_1.png', bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)

# ---------- B/C 함수 ----------
R0, R1 = 40 / 116, 672 / 2126
E_OBS = (R0 - R1) / R0; BC_OBS = 1.92584570797695
def bc(s, x):
    r = (R0 - (1 - s) * x) / s
    return BC_OBS * ((r - R1) / r) / E_OBS

NAVY, LIGHT, ORANGE = '#1f3864', '#9fb3d1', '#d9622b'
def style(ax):
    for sp in ['top', 'right']: ax.spines[sp].set_visible(False)
    ax.grid(axis='y', color='#e3e3e3', lw=1); ax.set_axisbelow(True)

# ---------- <그림 4-1> 시나리오별 B/C ----------
names = ['A. 적격 기준 미적용\n(적격 100.0%)', 'B. 구성 가정-낮음\n(적격 79.6%)', 'C. 구성 가정-중간\n(적격 71.9%, 대표값)', 'D. 구성 가정-높음\n(적격 67.4%)', 'E. 지정 가정\n(적격 27.5%)']
mid = [1.93, 4.58, 5.32, 5.91, 6.78]; lo = [1.04, 2.46, 2.86, 3.18, 3.64]; hi = [4.78, 11.39, 13.22, 14.68, 16.83]
fig, ax = plt.subplots(figsize=(11.5, 5.0), dpi=200); style(ax)
x = np.arange(5)
cols = [LIGHT, NAVY, ORANGE, NAVY, NAVY]
ax.bar(x, mid, width=0.5, color=cols, zorder=2)
for i in range(5):
    ax.plot([i, i], [lo[i], hi[i]], color='#98a3ae', lw=2.2, zorder=3)
    ax.scatter([i, i], [lo[i], hi[i]], color='#555', s=34, zorder=4)
    ax.text(i + 0.07, hi[i] + 0.25, f'{hi[i]:.2f}', fontsize=11, color='#555')
    ax.text(i + 0.07, lo[i] - 0.15, f'{lo[i]:.2f}', fontsize=11, color='#555', va='top')
    ax.text(i + 0.27, mid[i] + 0.1, f'{mid[i]:.2f}', fontsize=14, fontweight='bold', va='bottom', color='#111')
ax.axhline(1, color=RED, ls='--', lw=1.4); ax.text(-0.42, 1.12, 'B/C = 1', color=RED, fontsize=11)
ax.set_xticks(x); ax.set_xticklabels(names, fontsize=11.5); ax.set_ylabel('B/C(현재가치 4.5%)', fontsize=12); ax.set_ylim(0, 19.8)
ax.text(4.45, 19.2, '막대: 효과 5년 반감  ·  점: 3년 한정(아래)~평생 유지(위)', ha='right', fontsize=11, color='#444')
fig.savefig(OUT + '/fig_4_1.png', bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)

# ---------- <그림 4-2> 적격자 비율에 따른 B/C ----------
fig, ax = plt.subplots(figsize=(11.5, 5.4), dpi=200); style(ax)
s = np.linspace(0.30, 1.0, 300)
for xv, col, lab, lw in [(0.176, ORANGE, '제외 대상 재복역률 17.6%(구성 가정-중간)', 3.2), (0.20, RED, '20%', 2.2), (0.25, LIGHT, '25%', 2.2), (0.306, NAVY, '30.6%(교육 미지정 실측, 대안)', 2.6)]:
    ax.plot(s * 100, bc(s, xv), color=col, lw=lw, label=lab)
ax.axhline(1.93, color='#98a3ae', ls='--', lw=1.3); ax.text(99, 1.55, '적격 기준 미적용 1.93', ha='right', fontsize=11, color='#7a8591')
cx, cy = 71.9, bc(0.719, 0.176)
ax.scatter([cx], [cy], s=110, color=ORANGE, zorder=5, ec='white', lw=1.5)
ax.annotate('대표값(시나리오 C)\n적격 71.9% → B/C 5.32', xy=(cx, cy), xytext=(75, 7.4), fontsize=12,
            arrowprops=dict(arrowstyle='->', color=ORANGE, lw=1.6))
ax.scatter([71.9], [bc(0.719, 0.306)], s=60, color=NAVY, zorder=5)
ax.text(70.5, bc(0.719, 0.306) - 0.75, '2.82', fontsize=11, color=NAVY, ha='right')
ax.set_xlim(30, 100); ax.set_ylim(0, 12); ax.set_xlabel('비교 집단 가운데 적격자 비율(%)', fontsize=12); ax.set_ylabel('B/C(현재가치 4.5%, 5년 반감)', fontsize=12)
ax.legend(frameon=False, fontsize=11, loc='upper right', bbox_to_anchor=(1.0, 1.02))
fig.savefig(OUT + '/fig_4_2.png', bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)
print('C check', round(bc(0.719, 0.176), 2), 'alt', round(bc(0.719, 0.306), 2), 'E', round(bc(0.275, 0.306), 2))
