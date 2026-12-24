"""
figure_style.py - one look for every figure of every program: the font, the sizes, the line width, the colours and
what a saved file is worth. Kept in shared.py, so a change in one program shows in all five.

    style()                 the style now, as a dict (the built-in one where nothing was chosen)
    set_style(d)            change some of it
    PRESETS                 'Journal', 'Presentation', 'Poster', 'Thesis' - the four that cover almost everything
    rc(theme_rc=None)       matplotlib settings: the style, with the dark theme on top of it
    apply(ax)               the things rc cannot do (the spines, the ticks pointing out)
    COLOURS                 the line colours, in order, readable for colour-blind readers

A journal asks for a figure a single column wide with 7 pt text; a talk needs 16 pt and thick lines. Choosing that
once, for all five programs, is the whole point of this.
"""
import shared

KEY = 'figure_style'
COLOURS = ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#56B4E9', '#8C564B', '#555555']
BUILT_IN = dict(preset='Journal', font='DejaVu Sans', size=9.0, line=1.0, width_cm=8.5, height_cm=6.0, dpi=600,
                grid=False, top_right_box=False, ticks_out=True, legend_frame=False, colours=list(COLOURS),
                bold_labels=False)
PRESETS = {
    'Journal': dict(size=9.0, line=1.0, width_cm=8.5, height_cm=6.0, dpi=600, grid=False, ticks_out=True,
                    top_right_box=False, legend_frame=False, bold_labels=False),
    'Presentation': dict(size=16.0, line=2.2, width_cm=25.4, height_cm=14.3, dpi=200, grid=False, ticks_out=True,
                         top_right_box=False, legend_frame=False, bold_labels=True),
    'Poster': dict(size=22.0, line=3.0, width_cm=30.0, height_cm=20.0, dpi=300, grid=False, ticks_out=True,
                   top_right_box=False, legend_frame=False, bold_labels=True),
    'Thesis': dict(size=11.0, line=1.2, width_cm=14.0, height_cm=9.0, dpi=400, grid=True, ticks_out=True,
                   top_right_box=True, legend_frame=True, bold_labels=False),
}


def chosen():
    """True when the user has actually set a style. Until then nothing of this touches a figure."""
    return isinstance(shared.get(KEY, None), dict)


def style():
    d = dict(BUILT_IN); got = shared.get(KEY, {})
    if isinstance(got, dict):
        d.update({k: v for k, v in got.items() if k in BUILT_IN})
    if not isinstance(d.get('colours'), list) or not d['colours']:
        d['colours'] = list(COLOURS)
    return d


def set_style(changes):
    d = style(); d.update({k: v for k, v in dict(changes).items() if k in BUILT_IN})
    shared.put(KEY, d); return d


def use_preset(name):
    """One of PRESETS, keeping the font and the colours you chose."""
    if name not in PRESETS:
        raise KeyError(f'No such preset: {name}')
    return set_style(dict(PRESETS[name], preset=name))


def size_inches(d=None):
    d = d or style()
    return (float(d['width_cm']) / 2.54, float(d['height_cm']) / 2.54)


def rc(theme_rc=None, d=None):
    """Matplotlib rc for a figure of this style; theme_rc (theme.mpl_rc()) goes on top, so dark stays dark."""
    d = d or style(); s = float(d['size'])
    out = {'font.family': 'sans-serif', 'font.sans-serif': [str(d['font']), 'DejaVu Sans', 'Arial'],
           'font.size': s, 'axes.labelsize': s, 'axes.titlesize': s * 1.1, 'xtick.labelsize': s * 0.9,
           'ytick.labelsize': s * 0.9, 'legend.fontsize': s * 0.9,
           'lines.linewidth': float(d['line']), 'axes.linewidth': max(0.5, float(d['line']) * 0.8),
           'xtick.direction': 'out' if d['ticks_out'] else 'in', 'ytick.direction': 'out' if d['ticks_out'] else 'in',
           'xtick.major.width': max(0.5, float(d['line']) * 0.8), 'ytick.major.width': max(0.5, float(d['line']) * 0.8),
           'axes.grid': bool(d['grid']), 'grid.linewidth': max(0.3, float(d['line']) * 0.5),
           'axes.spines.top': bool(d['top_right_box']), 'axes.spines.right': bool(d['top_right_box']),
           'legend.frameon': bool(d['legend_frame']), 'savefig.dpi': int(d['dpi']), 'figure.dpi': 100,
           'axes.labelweight': 'bold' if d['bold_labels'] else 'normal',
           'savefig.bbox': 'tight', 'savefig.pad_inches': 0.02}
    try:
        from matplotlib import cycler
        out['axes.prop_cycle'] = cycler(color=list(d['colours']))
    except Exception:
        pass
    if theme_rc:
        out.update(theme_rc)
    return out


SAVING = ('savefig.dpi', 'savefig.bbox', 'savefig.pad_inches', 'figure.dpi', 'figure.figsize')


def context(d=None, on=None):
    """Use this around a figure that is being drawn for export: with figure_style.context(): ...

    Only the look (fonts, lines, colours, axes) is set. The size and the resolution are left to whoever is saving,
    which asked the user for them; a trimmed edge would make the picture a different size than the one asked for.
    on=False gives a context that changes nothing, for a window that must keep its own look."""
    import contextlib

    import matplotlib
    if on is False or (d is None and not chosen()):          # untouched settings change nothing: every figure stays as it was
        return contextlib.nullcontext()
    return matplotlib.rc_context({k: v for k, v in rc(None, d).items() if k not in SAVING})


def apply(ax, d=None):
    """What rc cannot set on an axis that already exists."""
    d = d or style()
    for side in ('top', 'right'):
        if side in ax.spines:
            ax.spines[side].set_visible(bool(d['top_right_box']))
    ax.tick_params(direction='out' if d['ticks_out'] else 'in', labelsize=float(d['size']) * 0.9)
    ax.grid(bool(d['grid']))
    return ax


def says(d=None):
    d = d or style()
    return (f"{d['preset']}: {d['font']} {d['size']:g} pt, lines {d['line']:g} pt, "
            f"{d['width_cm']:g} × {d['height_cm']:g} cm, saved at {int(d['dpi'])} dpi.")
