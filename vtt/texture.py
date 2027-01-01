"""Filter-based texture for the level renderer.

These use feTurbulence with the lighting primitives and feDisplacementMap, which CairoSVG cannot run
(it implements only feOffset, feBlend and feFlood). `env.filters_supported()` decides whether they are
emitted at all, so the build degrades to drawn patterns rather than rendering blank.

Everything here is baked to WebP at build time, so filter cost is a build concern only: chains can be
far longer than any web guidance would allow.
"""
import zlib


def relief(fid, base_freq="0.05", octaves=5, surface=2.4, light="#ffffff", azimuth=45, elevation=58, seed=1):
    """Noisy surface lit from one side: the general-purpose 'this is a material' filter.
    Multiply it over flat colour to get stone, plaster or packed earth."""
    return (f'<filter id="{fid}" x="0%" y="0%" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{base_freq}" numOctaves="{octaves}" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feDiffuseLighting in="n" lighting-color="{light}" surfaceScale="{surface}" result="lit">'
            f'<feDistantLight azimuth="{azimuth}" elevation="{elevation}"/></feDiffuseLighting>'
            f'<feColorMatrix in="lit" type="saturate" values="0"/></filter>')

def wet_relief(fid, base_freq=0.03, octaves=4, surface=3.0, spec=1.1, exponent=28, seed=3):
    """Relief plus a specular highlight: water, ice, varnish, anything with a sheen."""
    return (f'<filter id="{fid}" x="0%" y="0%" width="100%" height="100%">'
            f'<feTurbulence type="turbulence" baseFrequency="{base_freq}" numOctaves="{octaves}" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feDiffuseLighting in="n" lighting-color="#dbe9f2" surfaceScale="{surface}" result="d">'
            f'<feDistantLight azimuth="235" elevation="52"/></feDiffuseLighting>'
            f'<feSpecularLighting in="n" surfaceScale="{surface}" specularConstant="{spec}" specularExponent="{exponent}"'
            f' lighting-color="#ffffff" result="s"><feDistantLight azimuth="235" elevation="62"/></feSpecularLighting>'
            f'<feComposite in="s" in2="d" operator="arithmetic" k1="0" k2="1" k3="0.9" k4="0"/></filter>')

def roughen(fid, scale=1.6, base_freq=0.045, octaves=3, seed=7):
    """Break machine-straight edges. Small scale only: enough to read as cut stone, not as melted."""
    return (f'<filter id="{fid}" x="-6%" y="-6%" width="112%" height="112%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{base_freq}" numOctaves="{octaves}" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/>'
            f'</filter>')

def streak(fid, base_freq="0.004 0.13", octaves=4, contrast=2.2, mid=0.5, seed=3):
    """Directional fibre: wood grain, brushed metal, woven cloth. Contrast-based rather than lit,
    because lighting flattens anisotropic noise into a barely visible ripple."""
    return (f'<filter id="{fid}" x="0%" y="0%" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{base_freq}" numOctaves="{octaves}" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feColorMatrix in="n" type="saturate" values="0" result="g"/>'
            f'<feComponentTransfer in="g">'
            f'<feFuncR type="linear" slope="{contrast}" intercept="{mid - contrast * 0.5:.3f}"/>'
            f'<feFuncG type="linear" slope="{contrast}" intercept="{mid - contrast * 0.5:.3f}"/>'
            f'<feFuncB type="linear" slope="{contrast}" intercept="{mid - contrast * 0.5:.3f}"/>'
            f'<feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer></filter>')

def grain(fid, base_freq=0.62, octaves=3, seed=11):
    """Paper grain, for multiplying over the finished image."""
    return (f'<filter id="{fid}" x="0%" y="0%" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{base_freq}" numOctaves="{octaves}" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feColorMatrix in="n" type="saturate" values="0"/></filter>')

def ink_bleed(fid, blur=0.6, slope=3.4, intercept=-0.7):
    """Spread and darken an alpha edge, the way ink creeps into paper fibres."""
    return (f'<filter id="{fid}" x="-10%" y="-10%" width="120%" height="120%">'
            f'<feGaussianBlur in="SourceAlpha" stdDeviation="{blur}" result="b"/>'
            f'<feComponentTransfer in="b" result="e"><feFuncA type="linear" slope="{slope}" intercept="{intercept}"/></feComponentTransfer>'
            f'<feComposite in="SourceGraphic" in2="e" operator="over"/></filter>')

def soot(fid, base_freq=0.012, octaves=4, seed=5):
    """Large, soft blotches for damp, soot and staining. Use as a mask over a dark flood."""
    return (f'<filter id="{fid}" x="0%" y="0%" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{base_freq}" numOctaves="{octaves}" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feColorMatrix in="n" type="luminanceToAlpha" result="a"/>'
            f'<feComponentTransfer in="a"><feFuncA type="gamma" exponent="3.2" amplitude="1.4"/></feComponentTransfer></filter>')

def all_defs(seed=1):
    """Every filter the level renderer uses, as one defs block."""
    return "".join([
        relief("fx_stone", 0.055, 5, 2.4, "#ffffff", 45, 58, seed),
        relief("fx_plaster", 0.10, 4, 1.4, "#ffffff", 60, 66, seed + 1),
        relief("fx_earth", 0.028, 5, 4.2, "#ffffff", 30, 44, seed + 2),
        # anisotropic noise: fine across the plank, stretched along it, which is how grain runs
        streak("fx_wood", "0.004 0.13", 4, 2.3, 0.62, seed + 3),
        streak("fx_wood_v", "0.13 0.004", 4, 2.3, 0.62, seed + 3),
        streak("fx_cloth", "0.09 0.09", 2, 1.5, 0.6, seed + 12),
        wet_relief("fx_water", 0.026, 4, 3.2, 1.2, 26, seed + 4),
        wet_relief("fx_ice", 0.015, 3, 2.2, 1.4, 42, seed + 5),
        # moving water: a fine ripple with almost no relief, so the surface reads as flow and not as masonry
        wet_relief("fx_flow", 0.085, 3, 1.35, 0.55, 36, seed + 11),
        roughen("fx_rough", 1.7, 0.045, 3, seed + 6),
        roughen("fx_rough_soft", 0.9, 0.07, 2, seed + 7),
        grain("fx_grain", 0.62, 3, seed + 8),
        soot("fx_soot", 0.012, 4, seed + 9),
        ink_bleed("fx_ink", 0.6, 3.4, -0.7),
    ])


# ---------------------------------------------------------------- baking
"""Rendering a full-canvas filter costs minutes at battlemap sizes, because every primitive runs over
every pixel. Baking each filter once into a seamless tile and repeating it gives the same surface for a
fraction of the work: feTurbulence's stitchTiles makes the noise join cleanly at the tile borders."""

def make_seamless(im, feather):
    """Fold a tile's overhang back onto its opposite edge with a cross-fade.

    stitchTiles alone is not enough here: the lighting primitives sample neighbouring pixels, so the
    borders still differ. Baking `size + feather` and folding the overhang guarantees a clean join
    whatever the filter chain does."""
    import numpy as np
    a = np.asarray(im.convert("RGB"), dtype=np.float32)
    H, W, _ = a.shape; size = W - feather
    # fold the right-hand overhang onto the left edge, across every row
    b = a[:, :size].copy()
    ramp = (np.arange(feather, dtype=np.float32) / feather)[None, :, None]
    b[:, :feather] = b[:, :feather] * ramp + a[:, size:size + feather] * (1 - ramp)
    # then fold the bottom overhang (already horizontally folded) onto the top edge
    out = b[:size, :].copy()
    ramp = (np.arange(feather, dtype=np.float32) / feather)[:, None, None]
    out[:feather, :] = out[:feather, :] * ramp + b[size:size + feather, :] * (1 - ramp)
    from PIL import Image
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))

def bake(fid, size=512, seed=1, feather=64):
    """Render one filter into a seamless square PNG tile. Returns raw PNG bytes."""
    import io, env
    big = size + feather
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{big}" height="{big}">'
           f'<defs>{all_defs(seed)}</defs>'
           f'<rect width="{big}" height="{big}" filter="url(#{fid})"/></svg>')
    im = env.rasterise(svg, 1.0, cache_key=f"tex-{fid}-{size}-{seed}")
    buf = io.BytesIO(); make_seamless(im, feather).save(buf, "PNG", optimize=True)
    return buf.getvalue()

def tile_pattern(pid, fid, px, size=512, seed=1, opacity=1.0):
    """A <pattern> that repeats a baked filter tile, scaled so `size` source pixels cover `px` user units."""
    import base64
    data = base64.b64encode(bake(fid, size, seed)).decode("ascii")
    return (f'<pattern id="{pid}" width="{px}" height="{px}" patternUnits="userSpaceOnUse">'
            f'<image href="data:image/png;base64,{data}" x="0" y="0" width="{px}" height="{px}"'
            f' preserveAspectRatio="none" opacity="{opacity}"/></pattern>')

def material_tile(struct_defs, struct_fill, fx_id, span_px, size=512, seed=1, opacity=0.85, feather=64):
    """Bake a finished material: the structural pattern (flagstone joints, plank seams) with the
    filter texture already multiplied into it.

    This is the whole performance trick. Compositing a blend layer over a 6000px battlemap costs
    seconds per pass; doing it once inside a 512px tile costs milliseconds, and the result tiles."""
    import io, env
    big = size + feather
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{big}" height="{big}">'
           f'<defs>{struct_defs}{all_defs(seed)}</defs>'
           f'<rect width="{big}" height="{big}" fill="{struct_fill}"/>'
           f'<g style="mix-blend-mode:multiply"><rect width="{big}" height="{big}" filter="url(#{fx_id})" opacity="{opacity}"/></g>'
           f'</svg>')
    im = env.rasterise(svg, 1.0, cache_key=f"mat-{fx_id}-{zlib.crc32((struct_defs+struct_fill).encode())%99999}-{size}-{seed}")
    buf = io.BytesIO(); make_seamless(im, feather).save(buf, "PNG", optimize=True)
    return buf.getvalue()

def material_pattern(pid, struct_defs, struct_fill, fx_id, span_px, size=512, seed=1, opacity=0.85):
    import base64
    data = base64.b64encode(material_tile(struct_defs, struct_fill, fx_id, span_px, size, seed, opacity)).decode("ascii")
    return (f'<pattern id="{pid}" width="{span_px}" height="{span_px}" patternUnits="userSpaceOnUse">'
            f'<image href="data:image/png;base64,{data}" width="{span_px}" height="{span_px}" preserveAspectRatio="none"/></pattern>')

def grade(im, grain_strength=0.13, soot_strength=0.20, vignette=0.42, seed=1, tile=512):
    """Final paper-and-ink grade, done on the raster rather than in SVG: grain, damp staining and a
    vignette are full-canvas operations, and NumPy does them in milliseconds where a renderer takes seconds."""
    import numpy as np, io
    from PIL import Image
    W, H = im.size
    a = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0

    def tiled(fid, sz):
        t = Image.open(io.BytesIO(bake(fid, sz, seed))).convert("L")
        reps = (int(np.ceil(H / sz)), int(np.ceil(W / sz)))
        return np.tile(np.asarray(t, dtype=np.float32) / 255.0, reps)[:H, :W, None]

    if grain_strength:
        g = tiled("fx_grain", tile)
        a *= (1.0 - grain_strength) + grain_strength * (g * 2.0).clip(0, 1)
    if soot_strength:
        s = tiled("fx_soot", 1024)
        a *= 1.0 - soot_strength * (1.0 - s)
    if vignette:
        ys, xs = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xs - W / 2) / (W / 2)) ** 2 + ((ys - H / 2) / (H / 2)) ** 2)
        a *= (1.0 - vignette * np.clip((r - 0.55) / 0.85, 0, 1) ** 1.6)[..., None]
    return Image.fromarray((a.clip(0, 1) * 255).astype("uint8"))
