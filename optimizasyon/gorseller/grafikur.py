"""Doğrusal programlama (iki değişkenli) grafik üretici.

Kısıtları (<=, >=, =, <, >) ve amaç fonksiyonunu (min/max) girin; uygun bölge
taralı olarak çizilir ve PNG olarak kaydedilebilir.

Gerekenler: matplotlib (numpy gerekmez), tkinter (Python ile birlikte gelir).
Çalıştırma:  python grafikur.py
"""

from __future__ import annotations

import base64
import io
import math
import tkinter as tk
from dataclasses import dataclass, field
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import matplotlib
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

OUT_DIR = Path(__file__).resolve().parent / "grafikler"

FIG_SIZE = (7.0, 5.9)  # inç; 150 dpi'de ~1050x885 piksel
AX_RECT = (0.02, 0.02, 0.96, 0.96)
AX_ASPECT = (FIG_SIZE[0] * AX_RECT[2]) / (FIG_SIZE[1] * AX_RECT[3])

PALETTE = ["#dc2626", "#ca8a04", "#16a34a", "#9333ea", "#0891b2", "#db2777", "#ea580c"]
BLUE = "#2563eb"
GREEN = "#15803d"
INK = "#111827"

matplotlib.rcParams["hatch.linewidth"] = 1.2
matplotlib.rcParams["mathtext.fontset"] = "dejavusans"

OPS = {"≤": "<=", "≥": ">=", "=": "=", "<": "<", ">": ">"}
STRICT = ("<", ">")


# --------------------------------------------------------------------------
# Model
# --------------------------------------------------------------------------
@dataclass
class Constraint:
    a1: float
    a2: float
    b: float
    op: str  # '<=', '>=', '=', '<', '>'
    shown: bool = True  # False: işaret kısıtları (x>=0) için, çizilmez

    @property
    def strict(self) -> bool:
        return self.op in STRICT


@dataclass
class Problem:
    constraints: list[Constraint] = field(default_factory=list)
    nonneg1: bool = True
    nonneg2: bool = True
    objective: tuple[str, float, float] | None = None  # ('min'|'max', c1, c2)
    draw_objective: bool = False
    limits: tuple[float | None, float | None, float | None, float | None] = (None,) * 4
    show_region_label: bool = True
    show_vertex_labels: bool = False
    show_grid: bool = True

    def all_constraints(self) -> list[Constraint]:
        cons = list(self.constraints)
        if self.nonneg1:
            cons.append(Constraint(1, 0, 0, ">=", shown=False))
        if self.nonneg2:
            cons.append(Constraint(0, 1, 0, ">=", shown=False))
        return cons


# --------------------------------------------------------------------------
# Geometri
# --------------------------------------------------------------------------
def num(v: float) -> str:
    s = f"{v:.6g}"
    return "0" if s in ("-0", "0") else s


def expr(a1: float, a2: float) -> str:
    """a1 x1 + a2 x2 ifadesini mathtext olarak yazar."""
    parts: list[str] = []
    for coef, var in ((a1, "x_1"), (a2, "x_2")):
        if abs(coef) < 1e-12:
            continue
        mag = abs(coef)
        body = var if abs(mag - 1) < 1e-12 else num(mag) + var
        if not parts:
            parts.append(("-" if coef < 0 else "") + body)
        else:
            parts.append(("-" if coef < 0 else "+") + body)
    return "".join(parts) or "0"


def convex_hull(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    pts = sorted(set((round(x, 7), round(y, 7)) for x, y in points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower: list[tuple[float, float]] = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 1e-12:
            lower.pop()
        lower.append(p)
    upper: list[tuple[float, float]] = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 1e-12:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def _normalized(c: Constraint) -> tuple[float, float, float, str]:
    n = math.hypot(c.a1, c.a2)
    return c.a1 / n, c.a2 / n, c.b / n, c.op


def _satisfied(p, cons, tol) -> bool:
    for a1, a2, b, op in cons:
        v = a1 * p[0] + a2 * p[1] - b
        if op in ("<=", "<"):
            if v > tol:
                return False
        elif op in (">=", ">"):
            if v < -tol:
                return False
        elif abs(v) > tol:
            return False
    return True


def feasible_vertices(constraints, box):
    """Kapalı uygun bölgenin (kutu ile kesilmiş) köşe noktaları (hull sırası)."""
    xl, xh, yl, yh = box
    cons = [_normalized(c) for c in constraints]
    box_cons = [(1, 0, xh, "<="), (1, 0, xl, ">="), (0, 1, yh, "<="), (0, 1, yl, ">=")]
    cons += box_cons
    tol = 1e-9 * (1 + max(abs(xl), abs(xh), abs(yl), abs(yh)))
    pts = []
    for i in range(len(cons)):
        for j in range(i + 1, len(cons)):
            a1, a2, b, _ = cons[i]
            c1, c2, d, _ = cons[j]
            det = a1 * c2 - c1 * a2
            if abs(det) < 1e-12:
                continue
            p = ((b * c2 - d * a2) / det, (a1 * d - c1 * b) / det)
            if _satisfied(p, cons, tol):
                pts.append(p)
    return convex_hull(pts)


def is_open_point(p, constraints) -> bool:
    """Nokta, kesin eşitsizlik (<, >) sınırı üzerindeyse bölgeye dahil değildir."""
    for c in constraints:
        if not c.strict:
            continue
        n = math.hypot(c.a1, c.a2)
        if abs(c.a1 * p[0] + c.a2 * p[1] - c.b) / n < 1e-7:
            return True
    return False


def line_points(a1, a2, b, view):
    xl, xh, yl, yh = view
    ext = max(xh - xl, yh - yl)
    if abs(a2) > abs(a1):
        xs = [xl - ext, xh + ext]
        ys = [(b - a1 * x) / a2 for x in xs]
    else:
        ys = [yl - ext, yh + ext]
        xs = [(b - a2 * y) / a1 for y in ys]
    return xs, ys


def auto_view(problem: Problem):
    cons = problem.all_constraints()
    pts: list[tuple[float, float]] = [(0.0, 0.0)]
    for c in cons:
        if c.shown:
            if abs(c.a1) > 1e-12:
                pts.append((c.b / c.a1, 0.0))
            if abs(c.a2) > 1e-12:
                pts.append((0.0, c.b / c.a2))
    for i in range(len(cons)):
        for j in range(i + 1, len(cons)):
            a, b = cons[i], cons[j]
            det = a.a1 * b.a2 - b.a1 * a.a2
            if abs(det) < 1e-12:
                continue
            pts.append(
                ((a.b * b.a2 - b.b * a.a2) / det, (a.a1 * b.b - b.a1 * a.b) / det)
            )
    if problem.nonneg1:
        pts = [p for p in pts if p[0] >= -1e-9]
    if problem.nonneg2:
        pts = [p for p in pts if p[1] >= -1e-9]

    def span(vals):
        lo, hi = min(vals + [0.0]), max(vals + [0.0])
        if hi - lo < 1e-9:
            lo, hi = lo - 1, hi + 1
        s = hi - lo
        return lo - 0.15 * s, hi + 0.35 * s

    xl, xh = span([p[0] for p in pts])
    yl, yh = span([p[1] for p in pts])
    return xl, xh, yl, yh


def resolve_view(problem: Problem):
    axl, axh, ayl, ayh = auto_view(problem)
    ux = problem.limits
    xl, xh, yl, yh = (
        ux[0] if ux[0] is not None else axl,
        ux[1] if ux[1] is not None else axh,
        ux[2] if ux[2] is not None else ayl,
        ux[3] if ux[3] is not None else ayh,
    )
    if all(v is None for v in ux):  # eksenleri yaklaşık eşit ölçekle
        sx, sy = xh - xl, yh - yl
        if sx / sy < AX_ASPECT:
            xh = xl + AX_ASPECT * sy
        else:
            yh = yl + sx / AX_ASPECT
    if xh <= xl or yh <= yl:
        raise ValueError("Eksen sınırları geçersiz (min < max olmalı).")
    return xl, xh, yl, yh


def solve_objective(problem: Problem, view):
    """Optimum çözümü bulur. -> (durum, noktalar, z, açıklama)"""
    sense, c1, c2 = problem.objective
    cons = problem.all_constraints()
    big = 1e4 * max(1.0, view[1] - view[0], view[3] - view[2], *(abs(v) for v in view))
    verts = feasible_vertices(cons, (-big, big, -big, big))
    if not verts:
        return "empty", [], None, "Uygun bölge boş."
    zs = [c1 * x + c2 * y for x, y in verts]
    best = min(zs) if sense == "min" else max(zs)
    ztol = 1e-7 * (1 + abs(best))
    chosen = [p for p, z in zip(verts, zs) if abs(z - best) <= ztol]
    real = [p for p in chosen if max(abs(p[0]), abs(p[1])) < big * (1 - 1e-6)]
    if not real:
        return "unbounded", [], None, "Amaç fonksiyonu sınırsız (optimum yok)."
    z = c1 * real[0][0] + c2 * real[0][1]
    note = ""
    if len(real) >= 2 or len(chosen) > len(real):
        note = " Alternatif optimum çözümler var."
    return "ok", real, z, note


# --------------------------------------------------------------------------
# Çizim
# --------------------------------------------------------------------------
def render(fig: Figure, problem: Problem) -> str:
    """Problemi fig üzerine çizer, özet metni döndürür."""
    view = resolve_view(problem)
    xl, xh, yl, yh = view
    fig.clear()
    ax = fig.add_axes(AX_RECT)
    ax.set_xlim(xl, xh)
    ax.set_ylim(yl, yh)
    ax.set_autoscale_on(False)

    # Eksenler (orijinden geçen oklu eksenler)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_position(("data", min(max(0, xl), xh)))
    ax.spines["bottom"].set_position(("data", min(max(0, yl), yh)))
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK)
        ax.spines[side].set_linewidth(1.4)
    ax.tick_params(colors="#374151", labelsize=11, length=4)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=8, steps=[1, 2, 2.5, 5, 10]))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=8, steps=[1, 2, 2.5, 5, 10]))
    if problem.show_grid:
        ax.grid(True, color="#e5e7eb", linewidth=1, zorder=0)
    ax.set_axisbelow(True)
    ax.plot(
        1,
        0,
        ">",
        color="black",
        ms=9,
        transform=ax.get_yaxis_transform(),
        clip_on=False,
        zorder=7,
    )
    ax.plot(
        0,
        1,
        "^",
        color="black",
        ms=9,
        transform=ax.get_xaxis_transform(),
        clip_on=False,
        zorder=7,
    )
    ax.annotate(
        "$x_1$",
        xy=(1, 0),
        xycoords=ax.get_yaxis_transform(),
        xytext=(0, -16),
        textcoords="offset points",
        ha="right",
        va="top",
        fontsize=14,
    )
    ax.annotate(
        "$x_2$",
        xy=(0, 1),
        xycoords=ax.get_xaxis_transform(),
        xytext=(12, -4),
        textcoords="offset points",
        ha="left",
        va="top",
        fontsize=14,
    )

    cons = problem.all_constraints()
    messages: list[str] = []

    # Uygun bölge
    mx, my = 0.05 * (xh - xl), 0.05 * (yh - yl)
    poly = feasible_vertices(cons, (xl - mx, xh + mx, yl - my, yh + my))
    if len(poly) >= 3:
        ax.fill(
            [p[0] for p in poly],
            [p[1] for p in poly],
            facecolor=(0.145, 0.388, 0.922, 0.16),
            edgecolor=(0.145, 0.388, 0.922, 0.55),
            hatch="//",
            linewidth=0,
            zorder=1,
        )
        if problem.show_region_label:
            area = cx = cy = 0.0
            for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
                f = x0 * y1 - x1 * y0
                area += f
                cx += (x0 + x1) * f
                cy += (y0 + y1) * f
            if abs(area) > 1e-12:
                cx, cy = cx / (3 * area), cy / (3 * area)
                ax.text(
                    min(max(cx, xl), xh),
                    min(max(cy, yl), yh),
                    "$D$",
                    color=BLUE,
                    fontsize=17,
                    ha="center",
                    va="center",
                    zorder=5,
                )
    elif len(poly) == 2:
        ax.plot(
            [poly[0][0], poly[1][0]],
            [poly[0][1], poly[1][1]],
            color=BLUE,
            lw=5,
            solid_capstyle="round",
            alpha=0.85,
            zorder=4,
        )
    elif not poly:
        messages.append("Uygun bölge boş.")

    # Kısıt doğruları
    color_i = 0
    for c in cons:
        if not c.shown:
            continue
        color = PALETTE[color_i % len(PALETTE)]
        color_i += 1
        label = f"${expr(c.a1, c.a2)}={num(c.b)}$" + (
            " (sınır dışı)" if c.strict else ""
        )
        xs, ys = line_points(c.a1, c.a2, c.b, view)
        ax.plot(
            xs,
            ys,
            color=color,
            lw=3.2,
            label=label,
            zorder=3,
            linestyle=(0, (4, 3)) if c.strict else "-",
            dash_capstyle="butt",
            solid_capstyle="butt",
        )

    # Köşe noktaları
    vertex_texts = []
    for p in poly:
        if not (xl <= p[0] <= xh and yl <= p[1] <= yh):
            continue
        opened = is_open_point(p, cons)
        ax.plot(
            [p[0]],
            [p[1]],
            "o",
            ms=10,
            zorder=6,
            mec=BLUE,
            mew=2.5,
            mfc="white" if opened else BLUE,
        )
        txt = f"({num(p[0])}, {num(p[1])})"
        vertex_texts.append(txt + (" [dahil değil]" if opened else ""))
        if problem.show_vertex_labels:
            ax.annotate(
                txt,
                p,
                xytext=(9, 9),
                textcoords="offset points",
                fontsize=10,
                zorder=8,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85),
            )
    if vertex_texts:
        messages.append("Köşe noktaları: " + ", ".join(vertex_texts))

    # Amaç fonksiyonu
    if problem.objective is not None:
        sense, c1, c2 = problem.objective
        status, pts, z, note = solve_objective(problem, view)
        word = "Min" if sense == "min" else "Maks"
        if status != "ok":
            messages.append(note)
        else:
            opened = any(is_open_point(p, cons) for p in pts)
            coords = " ve ".join(f"({num(p[0])}, {num(p[1])})" for p in pts)
            if opened:
                messages.append(
                    f"{word} değer {num(z)} (infimum/supremum) {coords} noktasında; "
                    f"nokta sınır dışı olduğu için ulaşılamaz.{note}"
                )
            else:
                messages.append(f"{word} z* = {num(z)}, x* = {coords}.{note}")
            if problem.draw_objective:
                xs, ys = line_points(c1, c2, z, view)
                ax.plot(
                    xs,
                    ys,
                    color=GREEN,
                    lw=2.4,
                    linestyle=(0, (1, 2.2)),
                    zorder=4,
                    dash_capstyle="round",
                    label=f"$z={expr(c1, c2)}={num(z)}$ ({word.lower()})",
                )
                for p in pts:
                    ax.plot(
                        [p[0]],
                        [p[1]],
                        "*",
                        ms=17,
                        mfc="#facc15",
                        mec=GREEN,
                        mew=1.6,
                        zorder=9,
                    )
                sgn = -1 if sense == "min" else 1
                n = math.hypot(c1, c2)
                length = 0.12 * min(xh - xl, yh - yl)
                p0 = pts[0]
                ax.annotate(
                    "",
                    xy=(p0[0] + sgn * c1 / n * length, p0[1] + sgn * c2 / n * length),
                    xytext=p0,
                    zorder=8,
                    arrowprops=dict(
                        arrowstyle="-|>", color=GREEN, lw=2.2, mutation_scale=16
                    ),
                )

    handles, labels = ax.get_legend_handles_labels()
    if handles:
        leg = ax.legend(
            loc="upper right", fontsize=12, framealpha=0.95, edgecolor="#e5e7eb"
        )
        leg.set_zorder(20)
    return "\n".join(messages)


def render_png_bytes(problem: Problem, dpi: int) -> tuple[bytes, str]:
    fig = Figure(figsize=FIG_SIZE, dpi=dpi, facecolor="white")
    info = render(fig, problem)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, facecolor="white")
    return buf.getvalue(), info


# --------------------------------------------------------------------------
# Arayüz
# --------------------------------------------------------------------------
def parse_num(text: str, what: str) -> float:
    s = text.strip().replace(",", ".")
    if not s:
        raise ValueError(f"{what} boş bırakılamaz.")
    try:
        return float(s)
    except ValueError:
        pass
    try:
        return float(Fraction(s))
    except (ValueError, ZeroDivisionError):
        raise ValueError(f"{what} sayı olmalı: '{text}'") from None


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Doğrusal Programlama Grafik Üretici")
        self.resizable(False, False)
        self.rows: list[dict] = []
        self.image = None

        left = ttk.Frame(self, padding=10)
        left.grid(row=0, column=0, sticky="ns")
        right = ttk.Frame(self, padding=(0, 10, 10, 10))
        right.grid(row=0, column=1)

        # Amaç fonksiyonu
        obj = ttk.LabelFrame(left, text="Amaç fonksiyonu", padding=8)
        obj.pack(fill="x")
        self.use_obj = tk.BooleanVar(value=False)
        self.sense = tk.StringVar(value="min")
        self.c1 = tk.StringVar(value="1")
        self.c2 = tk.StringVar(value="1")
        self.draw_obj = tk.BooleanVar(value=True)
        r = ttk.Frame(obj)
        r.pack(fill="x")
        ttk.Checkbutton(r, text="Kullan", variable=self.use_obj).pack(side="left")
        ttk.Combobox(
            r, textvariable=self.sense, values=["min", "max"], width=5, state="readonly"
        ).pack(side="left", padx=6)
        ttk.Label(r, text="z =").pack(side="left")
        ttk.Entry(r, textvariable=self.c1, width=6).pack(side="left", padx=2)
        ttk.Label(r, text="x₁ +").pack(side="left")
        ttk.Entry(r, textvariable=self.c2, width=6).pack(side="left", padx=2)
        ttk.Label(r, text="x₂").pack(side="left")
        ttk.Checkbutton(
            obj, text="Optimumda eş-değer doğrusunu ve yönü çiz", variable=self.draw_obj
        ).pack(anchor="w", pady=(6, 0))

        # Kısıtlar
        box = ttk.LabelFrame(
            left, text="Kısıtlar   a₁x₁ + a₂x₂  (≤ ≥ = < >)  b", padding=8
        )
        box.pack(fill="x", pady=8)
        self.rows_frame = ttk.Frame(box)
        self.rows_frame.pack(fill="x")
        ttk.Button(box, text="+ Kısıt ekle", command=self.add_row).pack(
            anchor="w", pady=(6, 0)
        )
        self.add_row("2", "2", "<", "6")
        self.add_row("1", "2", "≥", "2")

        # İşaret kısıtları
        sign = ttk.LabelFrame(left, text="Değişken işaretleri", padding=8)
        sign.pack(fill="x")
        self.nn1 = tk.BooleanVar(value=True)
        self.nn2 = tk.BooleanVar(value=True)
        ttk.Checkbutton(sign, text="x₁ ≥ 0", variable=self.nn1).pack(
            side="left", padx=(0, 14)
        )
        ttk.Checkbutton(sign, text="x₂ ≥ 0", variable=self.nn2).pack(side="left")

        # Eksen sınırları
        lim = ttk.LabelFrame(left, text="Eksen sınırları (boş = otomatik)", padding=8)
        lim.pack(fill="x", pady=8)
        self.limits = {k: tk.StringVar() for k in ("x min", "x max", "y min", "y max")}
        for i, (k, v) in enumerate(self.limits.items()):
            ttk.Label(lim, text=k).grid(
                row=i // 2, column=(i % 2) * 2, sticky="e", padx=(0, 4), pady=2
            )
            ttk.Entry(lim, textvariable=v, width=7).grid(
                row=i // 2, column=(i % 2) * 2 + 1, padx=(0, 12)
            )

        # Görünüm
        view = ttk.LabelFrame(left, text="Görünüm", padding=8)
        view.pack(fill="x")
        self.show_d = tk.BooleanVar(value=True)
        self.show_vl = tk.BooleanVar(value=False)
        self.show_grid = tk.BooleanVar(value=True)
        self.dpi = tk.StringVar(value="150")
        ttk.Checkbutton(view, text="Bölge etiketi (D)", variable=self.show_d).pack(
            anchor="w"
        )
        ttk.Checkbutton(
            view, text="Köşe koordinatlarını yaz", variable=self.show_vl
        ).pack(anchor="w")
        ttk.Checkbutton(view, text="Izgara", variable=self.show_grid).pack(anchor="w")
        d = ttk.Frame(view)
        d.pack(anchor="w", pady=(4, 0))
        ttk.Label(d, text="PNG çözünürlüğü (dpi):").pack(side="left")
        ttk.Entry(d, textvariable=self.dpi, width=6).pack(side="left", padx=4)

        # Butonlar
        btns = ttk.Frame(left)
        btns.pack(fill="x", pady=10)
        ttk.Button(btns, text="Çiz", command=self.draw).pack(
            side="left", expand=True, fill="x", padx=(0, 4)
        )
        ttk.Button(btns, text="PNG Kaydet…", command=self.save).pack(
            side="left", expand=True, fill="x"
        )

        self.info = ttk.Label(left, text="", wraplength=360, justify="left")
        self.info.pack(fill="x")

        self.preview = ttk.Label(right)
        self.preview.pack()

        self.bind("<Return>", lambda e: self.draw())
        self.draw()

    # -- kısıt satırları
    def add_row(self, a1="", a2="", op="≤", b=""):
        frame = ttk.Frame(self.rows_frame)
        frame.pack(fill="x", pady=2)
        row = dict(
            frame=frame,
            a1=tk.StringVar(value=a1),
            a2=tk.StringVar(value=a2),
            op=tk.StringVar(value="≤" if op == "<=" else op),
            b=tk.StringVar(value=b),
        )
        ttk.Entry(frame, textvariable=row["a1"], width=6).pack(side="left")
        ttk.Label(frame, text="x₁ +").pack(side="left", padx=2)
        ttk.Entry(frame, textvariable=row["a2"], width=6).pack(side="left")
        ttk.Label(frame, text="x₂").pack(side="left", padx=2)
        ttk.Combobox(
            frame, textvariable=row["op"], values=list(OPS), width=3, state="readonly"
        ).pack(side="left", padx=4)
        ttk.Entry(frame, textvariable=row["b"], width=6).pack(side="left")
        ttk.Button(frame, text="✕", width=3, command=lambda: self.remove_row(row)).pack(
            side="left", padx=(6, 0)
        )
        self.rows.append(row)

    def remove_row(self, row):
        row["frame"].destroy()
        self.rows.remove(row)

    # -- problem oluştur
    def build_problem(self) -> Problem:
        cons = []
        for i, r in enumerate(self.rows, 1):
            vals = [r["a1"].get().strip(), r["a2"].get().strip(), r["b"].get().strip()]
            if not any(vals):
                continue
            a1 = parse_num(vals[0] or "0", f"{i}. kısıt a₁")
            a2 = parse_num(vals[1] or "0", f"{i}. kısıt a₂")
            b = parse_num(vals[2], f"{i}. kısıt b")
            if a1 == 0 and a2 == 0:
                raise ValueError(f"{i}. kısıtta a₁ ve a₂ aynı anda 0 olamaz.")
            cons.append(Constraint(a1, a2, b, OPS[r["op"].get()]))
        if not cons and not (self.nn1.get() or self.nn2.get()):
            raise ValueError("En az bir kısıt girin.")

        objective = None
        if self.use_obj.get():
            c1 = parse_num(self.c1.get(), "Amaç c₁")
            c2 = parse_num(self.c2.get(), "Amaç c₂")
            if c1 == 0 and c2 == 0:
                raise ValueError(
                    "Amaç fonksiyonunda en az bir katsayı sıfırdan farklı olmalı."
                )
            objective = (self.sense.get(), c1, c2)

        limits = []
        for k, v in self.limits.items():
            s = v.get().strip()
            limits.append(parse_num(s, k) if s else None)

        return Problem(
            constraints=cons,
            nonneg1=self.nn1.get(),
            nonneg2=self.nn2.get(),
            objective=objective,
            draw_objective=self.draw_obj.get(),
            limits=tuple(limits),
            show_region_label=self.show_d.get(),
            show_vertex_labels=self.show_vl.get(),
            show_grid=self.show_grid.get(),
        )

    def draw(self):
        try:
            problem = self.build_problem()
            png, info = render_png_bytes(problem, 100)
        except ValueError as e:
            messagebox.showerror("Hata", str(e))
            return
        self.image = tk.PhotoImage(data=base64.b64encode(png))
        self.preview.configure(image=self.image)
        self.info.configure(text=info)

    def save(self):
        try:
            problem = self.build_problem()
            dpi = int(parse_num(self.dpi.get(), "dpi"))
            if not 30 <= dpi <= 1200:
                raise ValueError("dpi 30 ile 1200 arasında olmalı.")
            png, _ = render_png_bytes(problem, dpi)
        except ValueError as e:
            messagebox.showerror("Hata", str(e))
            return
        OUT_DIR.mkdir(exist_ok=True)
        path = filedialog.asksaveasfilename(
            title="PNG olarak kaydet",
            defaultextension=".png",
            filetypes=[("PNG", "*.png")],
            initialdir=OUT_DIR,
            initialfile=f"lp_{datetime.now():%Y%m%d_%H%M%S}.png",
        )
        if path:
            Path(path).write_bytes(png)
            self.info.configure(text=f"Kaydedildi: {path}")


if __name__ == "__main__":
    App().mainloop()
