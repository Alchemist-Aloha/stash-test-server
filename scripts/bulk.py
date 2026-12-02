"""Deterministic bulk content layered on top of fixtures/profile.json.

The handcrafted profile entries exercise specific features; the bulk layer
adds volume (long lists for paging and scrolling, long details, varied
performer/tag counts per scene). Everything is derived from SEED, so
generate_media.py, seed.py and verify.py expand the same entities on every
platform. Bulk names never collide with handcrafted ones.

The totals after expansion are written literally to profile.json's `expected`
block, so clients that only read counts need not reproduce this module.
"""

from __future__ import annotations

import random
from typing import Any

SEED = 20261201

SCENES = 190  # + 10 handcrafted = 200
IMAGE_GALLERIES = 37  # folder galleries; + 3 handcrafted = 40
IMAGES_PER_GALLERY = 4
LOOSE_IMAGES = 32  # 37 * 4 + 32 = 180; + 20 handcrafted = 200
PERFORMERS = 36  # + 4 handcrafted = 40
TAGS = 29  # + 11 handcrafted = 40
STUDIOS = 7  # + 3 handcrafted = 10
GROUPS = 7  # + 3 handcrafted = 10

FIRST = [
    "Ada", "Bea", "Cal", "Dov", "Eli", "Fen", "Gia", "Hal", "Ivo", "Jas", "Kai", "Lux",
    "Mio", "Nell", "Oto", "Pia", "Quin", "Rue", "Sol", "Tam", "Uma", "Vic", "Wren", "Xia",
    "Yara", "Zed",
]
LAST = [
    "Arden", "Brook", "Crane", "Dale", "Ellery", "Frost", "Grove", "Hale", "Ives", "Jordan",
    "Keene", "Lowell", "Marsh", "North", "Oakes", "Pryce", "Reyes", "Stone", "Thorne", "Vale",
]
WORDS = [
    "Amber", "Basalt", "Cobalt", "Dune", "Ember", "Fjord", "Glacier", "Harbor", "Indigo",
    "Juniper", "Kelp", "Lagoon", "Meadow", "Nimbus", "Opal", "Pine", "Quartz", "Reef",
    "Saffron", "Tundra", "Umber", "Velvet", "Willow", "Zephyr", "Cinder", "Drift", "Echo",
    "Flint", "Gale", "Haze", "Iris", "Jade", "Lumen", "Mist", "Nova", "Orbit", "Prism",
]
NOUNS = [
    "Study", "Sketch", "Etude", "Passage", "Loop", "Field", "Signal", "Pattern", "Bloom",
    "Current", "Horizon", "Fragment", "Sequence", "Interlude", "Pulse",
]
SENTENCES = [
    "A slow pan across procedurally generated texture.",
    "The palette shifts gradually as the pattern evolves over time.",
    "Recorded entirely from synthetic sources, so no real footage appears here.",
    "Useful for checking how long descriptions wrap, truncate and expand.",
    "Each frame is rendered by an ffmpeg filter graph at a fixed seed.",
    "The camera never moves; only the field underneath it changes.",
    "Watch for the moment the cells settle into a stable oscillation.",
    "Contrast rises toward the end before the sequence fades out.",
    "This scene intentionally carries more text than most layouts expect.",
    "Lorem-free filler written to read naturally in every client language test.",
    "Edges are left hard so scaling artifacts are easy to spot.",
    "Audio is a plain sine tone so volume and mute controls can be verified.",
]
TAG_WORDS = [
    "Aerial", "Ambient", "Blue Hour", "Cinematic", "Closeup", "Cold", "Duotone", "Fast",
    "Gradient", "Grain", "High Contrast", "Kinetic", "Loopable", "Macro", "Minimal",
    "Monochrome", "Neon", "Noise", "Pastel", "Retro", "Slow", "Soft", "Static", "Storm",
    "Symmetry", "Texture", "Timelapse", "Warm", "Wide",
]
COUNTRIES = ["US", "GB", "DE", "FR", "JP", "BR", "AU", "CA", "SE", "IT", "ES", "NZ"]
GENDERS = ["FEMALE", "MALE", "NON_BINARY", "TRANSGENDER_FEMALE", "TRANSGENDER_MALE", "INTERSEX"]

# Video sources: textured filters so perceptual hashes differ between scenes.
SIZES = [(1280, 720)] * 5 + [(854, 480)] * 3 + [(720, 1280), (960, 960)]


def _colour(rng: random.Random) -> str:
    return f"0x{rng.randrange(0x1000000):06x}"


def _video_src(rng: random.Random, i: int, w: int, h: int) -> str:
    kind = i % 4
    if kind == 0:
        cw, ch = max(w // 4, 64), max(h // 4, 64)
        return (f"life=size={cw}x{ch}:rate=24:ratio=0.{rng.randint(2, 6)}:seed={rng.randrange(1 << 30)}"
                f":life_color={_colour(rng)}:death_color={_colour(rng)}:mold=10:mold_color={_colour(rng)},"
                f"scale={w}:{h}:flags=neighbor")
    if kind == 1:
        cw = max(w // 4, 64)
        return (f"cellauto=size={cw}x{max(h // 4, 64)}:rate=24:rule={rng.choice([18, 30, 45, 73, 90, 105, 110, 150])}"
                f":random_seed={rng.randrange(1 << 30)}:scroll=1,scale={w}:{h}:flags=neighbor,"
                f"format=yuv420p,hue=H=2*PI*t/{rng.randint(5, 20)}:s={rng.uniform(1, 3):.2f}")
    if kind == 2:
        return (f"mandelbrot=size={w}x{h}:rate=24:start_x={rng.uniform(-1.5, 0.3):.4f}"
                f":start_y={rng.uniform(-0.6, 0.6):.4f}:start_scale={rng.uniform(0.5, 3):.2f}"
                f":end_scale={rng.uniform(0.01, 0.3):.3f}")
    return (f"gradients=size={w}x{h}:rate=24:speed=0.0{rng.randint(1, 5)}:nb_colors={rng.randint(3, 6)}"
            f":type={rng.choice(['linear', 'radial', 'circular', 'spiral'])}:seed={rng.randrange(1 << 30)}"
            f":c0={_colour(rng)}:c1={_colour(rng)}:c2={_colour(rng)}:c3={_colour(rng)}"
            f":c4={_colour(rng)}:c5={_colour(rng)}")


def _still_src(rng: random.Random, w: int, h: int) -> str:
    return (f"gradients=size={w}x{h}:nb_colors={rng.randint(2, 5)}:seed={rng.randrange(1 << 30)}"
            f":type={rng.choice(['linear', 'radial', 'circular', 'spiral'])}"
            f":c0={_colour(rng)}:c1={_colour(rng)}:c2={_colour(rng)}:c3={_colour(rng)}:c4={_colour(rng)}")


def _details(rng: random.Random) -> str | None:
    """Empty, short, long or multi-paragraph details, roughly evenly."""
    shape = rng.randrange(4)
    if shape == 0:
        return None
    if shape == 1:
        return rng.choice(SENTENCES)
    paragraphs = 1 if shape == 2 else rng.randint(2, 5)
    return "\n\n".join(
        " ".join(rng.sample(SENTENCES, rng.randint(4, 10))) for _ in range(paragraphs)
    )


def _skewed(rng: random.Random, p_none: float, rate: float, cap: int) -> int:
    return 0 if rng.random() < p_none else min(cap, 1 + int(rng.expovariate(rate)))


def _date(rng: random.Random, start: int = 2015, end: int = 2026) -> str:
    return f"{rng.randint(start, end)}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"


def expand(profile: dict[str, Any]) -> dict[str, Any]:
    """Return the bulk entities as profile-shaped data plus media recipes.

    Keys: tags, studios, performers, groups, scenes, images, galleries (profile
    shapes), and media: {"videos": [(path, src, seconds, audio_hz)],
    "stills": {path: src}, "assets": {name: src}}.
    """
    rng = random.Random(SEED)
    base_tags = [t["name"] for t in profile["tags"]]
    base_studios = [s["name"] for s in profile["studios"]]
    base_performers = [p["name"] for p in profile["performers"]]
    base_groups = [g["name"] for g in profile["groups"] if not g.get("sub_groups")]

    assets: dict[str, str] = {}

    tags = []
    for i, word in enumerate(TAG_WORDS[:TAGS]):
        tag: dict[str, Any] = {"name": word}
        if i % 3 == 0:
            tag["parents"] = [rng.choice(base_tags[:9])]
        if i % 4 == 0:
            tag["description"] = rng.choice(SENTENCES)
        tags.append(tag)
    all_tags = base_tags + [t["name"] for t in tags]

    studios = []
    for i in range(STUDIOS):
        name = f"{WORDS[i]} {rng.choice(['Films', 'Works', 'Lab', 'Pictures', 'Media'])}"
        asset = f"bulk_studio_{i:02d}.png"
        assets[asset] = _still_src(rng, 512, 256)
        studios.append({
            "name": name,
            "parent": "Meridian Media Group" if i % 2 == 0 else None,
            "rating100": rng.choice([None, 40, 60, 80, 100]),
            "details": _details(rng),
            "image": asset,
        })
    all_studios = base_studios + [s["name"] for s in studios]

    names = [f"{f} {l}" for f in FIRST for l in LAST]
    rng.shuffle(names)
    performers = []
    for i, name in enumerate(names[:PERFORMERS]):
        perf: dict[str, Any] = {
            "name": name,
            "gender": rng.choice(GENDERS),
            "birthdate": _date(rng, 1975, 2004),
            "country": rng.choice(COUNTRIES),
            "height_cm": rng.randint(150, 200),
            "rating100": rng.choice([None, 20, 40, 60, 80, 100]),
            "favorite": i % 7 == 0,
            "details": _details(rng),
            "tags": rng.sample(all_tags, rng.randint(0, 4)),
        }
        if i % 5 != 4:  # every fifth performer has no image
            asset = f"bulk_performer_{i:02d}.png"
            assets[asset] = _still_src(rng, 600, 900)
            perf["image"] = asset
        performers.append(perf)
    all_performers = base_performers + [p["name"] for p in performers]

    groups = []
    for i in range(GROUPS):
        asset = f"bulk_group_{i:02d}.png"
        assets[asset] = _still_src(rng, 600, 900)
        groups.append({
            "name": f"{WORDS[-1 - i]} Anthology",
            "studio": rng.choice(all_studios),
            "date": _date(rng),
            "synopsis": _details(rng),
            "tags": rng.sample(all_tags, rng.randint(0, 3)),
            "front_image": asset,
        })
    all_groups = base_groups + [g["name"] for g in groups]
    group_next_index = {g: 100 for g in all_groups}  # clear of handcrafted indexes

    videos = []
    scenes: dict[str, dict[str, Any]] = {}
    used_titles: set[str] = set()
    for i in range(SCENES):
        w, h = rng.choice(SIZES)
        seconds = rng.randint(10, 40)
        path = f"Bulk/{i // 50:02d}/bulk_{i:03d}.mp4"
        videos.append((path, _video_src(rng, i, w, h), seconds, rng.choice([None, 220, 330, 440, 550, 660])))
        title = f"{rng.choice(WORDS)} {rng.choice(NOUNS)}"
        while title in used_titles:
            title += f" {len(used_titles) % 9 + 2}"
        used_titles.add(title)
        scene: dict[str, Any] = {
            "title": title,
            "details": _details(rng),
            "date": _date(rng),
            "rating100": rng.choice([None, 20, 40, 60, 80, 100]),
            "organized": rng.random() < 0.3,
            "studio": rng.choice([None, *all_studios]),
            # Skewed toward few (some none, most 1-4) with a long tail for overflow layouts.
            "performers": rng.sample(all_performers, _skewed(rng, 0.2, 0.4, len(all_performers))),
            "tags": rng.sample(all_tags, _skewed(rng, 0.1, 0.18, len(all_tags))),
            "o_count": rng.choice([0, 0, 0, 1, 2, 5]),
            "play_count": rng.choice([0, 0, 1, 3]),
        }
        if rng.random() < 0.15:
            g = rng.choice(all_groups)
            scene["groups"] = [{"name": g, "scene_index": group_next_index[g]}]
            group_next_index[g] += 1
        scenes[path] = {k: v for k, v in scene.items() if v not in (None, [], 0, False)}

    stills: dict[str, str] = {}
    images: dict[str, dict[str, Any]] = {}
    galleries = []

    def add_image(path: str) -> None:
        w, h = rng.choice([(1600, 1067), (1067, 1600), (1200, 1200), (1920, 1080)])
        stills[path] = _still_src(rng, w, h)
        images[path] = {
            k: v for k, v in {
                "title": f"{rng.choice(WORDS)} {rng.choice(['Plate', 'Frame', 'Still', 'Print'])} {len(images) + 1}",
                "rating100": rng.choice([None, 40, 60, 80, 100]),
                "performers": rng.sample(all_performers, rng.choice([0, 0, 1, 2])),
                "tags": rng.sample(all_tags, rng.randint(0, 3)),
            }.items() if v not in (None, [])
        }

    scene_keys = list(scenes)
    for gi in range(IMAGE_GALLERIES):
        folder = f"Bulk Galleries/Gallery {gi + 1:02d}"
        for j in range(IMAGES_PER_GALLERY):
            add_image(f"{folder}/plate_{j + 1:02d}.jpg")
        galleries.append({
            k: v for k, v in {
                "folder": folder,
                "title": f"{rng.choice(WORDS)} Collection {gi + 1}",
                "date": _date(rng),
                "details": _details(rng),
                "rating100": rng.choice([None, 40, 60, 80, 100]),
                "studio": rng.choice([None, *all_studios]),
                "performers": rng.sample(all_performers, rng.randint(0, 3)),
                "tags": rng.sample(all_tags, rng.randint(0, 3)),
                "scenes": rng.sample(scene_keys, rng.choice([0, 0, 1])),
            }.items() if v not in (None, [])
        })
    for j in range(LOOSE_IMAGES):
        add_image(f"Bulk Loose/loose_{j + 1:03d}.jpg")

    return {
        "tags": tags,
        "studios": [{k: v for k, v in s.items() if v is not None} for s in studios],
        "performers": [{k: v for k, v in p.items() if v not in (None, [])} for p in performers],
        "groups": [{k: v for k, v in g.items() if v not in (None, [])} for g in groups],
        "scenes": scenes,
        "images": images,
        "galleries": galleries,
        "media": {"videos": videos, "stills": stills, "assets": assets},
    }


def merged(profile: dict[str, Any]) -> dict[str, Any]:
    """Profile with bulk entities appended (handcrafted entries come first)."""
    bulk = expand(profile)
    out = dict(profile)
    for key in ("tags", "studios", "performers", "groups", "galleries"):
        out[key] = [*profile[key], *bulk[key]]
    for key in ("scenes", "images"):
        out[key] = {**profile[key], **bulk[key]}
    return out
