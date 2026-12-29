"""Are two museum cards prints of the same photograph?

For two prints of one negative every fixed detail (fingers, folds, furniture, backdrop) must fall in the same place after
one flat (affine) mapping of the whole frame. A second exposure, or another sitter in the same studio, cannot do that.

Method: both images are scaled to a height of 1100 px; SIFT key points; ratio test 0.75; affine map with MAGSAC
(threshold 4 px). Reported: number of agreeing points, median residual, and the mean shift that remains in each ninth
of the frame (near and far objects would shift apart if the camera had moved).
Controls: every image is also compared with every image it should NOT match.

    python match_images.py            # all pairs, writes ../data/match_*.csv and ../figures/overlay_*.jpg
    python match_images.py a.jpg b.jpg    # any two images
"""
import csv
import itertools
import os
import sys

import cv2
import numpy as np

IMG = "../data/images/"
PAIRS = [("rijksmuseum_RP-F-F20247", "nordiska_NMA.0040218"), ("rijksmuseum_RP-F-F20248", "nordiska_NMA.0040161"),
         ("rijksmuseum_RP-F-F24925", "nordiska_NMA.0042851"), ("mares_S-21905", "bnf_DeVinck-16665"),
         ("mares_S-10588", "girona_101066")]
CROP = {"bnf_DeVinck-16665": (0.281, 0.214, 0.704, 0.670)}  # the photograph itself, without the album page around it
H = 1100


def load(path, crop=None):
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if g is None:
        raise SystemExit(f"cannot read {path}")
    if crop:
        h, w = g.shape
        g = g[int(crop[1] * h):int(crop[3] * h), int(crop[0] * w):int(crop[2] * w)]
    return cv2.resize(g, (int(g.shape[1] * H / g.shape[0]), H), interpolation=cv2.INTER_AREA if g.shape[0] > H else cv2.INTER_CUBIC)


def compare(A, B):
    cv2.setRNGSeed(1)
    sift = cv2.SIFT_create(6000, contrastThreshold=0.02)
    ka, da = sift.detectAndCompute(A, None)
    kb, db = sift.detectAndCompute(B, None)
    m = [x for x, y in cv2.BFMatcher().knnMatch(da, db, k=2) if x.distance < 0.75 * y.distance]
    if len(m) < 4:
        return dict(candidates=len(m), agree=0)
    P = np.float32([ka[x.queryIdx].pt for x in m])
    Q = np.float32([kb[x.trainIdx].pt for x in m])
    M, ok = cv2.estimateAffine2D(Q, P, method=cv2.USAC_MAGSAC, ransacReprojThreshold=4)
    if M is None:
        return dict(candidates=len(m), agree=0)
    ok = ok.ravel() > 0
    r = Q @ M[:, :2].T + M[:, 2] - P
    return dict(candidates=len(m), agree=int(ok.sum()), P=P[ok], Q=Q[ok], r=r[ok], M=M,
                median=float(np.median(np.linalg.norm(r[ok], axis=1))))


def spread(c, shape):
    """Share of the frame covered by the agreeing points (their convex hull)."""
    if c["agree"] < 3:
        return 0.0
    return cv2.contourArea(cv2.convexHull(c["P"])) / (shape[0] * shape[1])


def zones(c, shape):
    """Median residual shift (dx, dy) in each ninth of the frame, for ninths with more than two points."""
    h, w = shape
    out = []
    for y, x in itertools.product(range(3), range(3)):
        k = (c["P"][:, 1] // (h / 3) == y) & (c["P"][:, 0] // (w / 3) == x)
        if k.sum() > 2:
            out.append((y, x, int(k.sum()), *np.median(c["r"][k], axis=0)))
    return out


def overlay(A, B, M, path):
    """Left: first card. Middle: second card mapped onto it. Right: first in red, second in cyan (grey = agreement)."""
    W = cv2.warpAffine(B, M, (A.shape[1], A.shape[0]), borderValue=255)
    clahe = cv2.createCLAHE(2.0, (8, 8))
    a, b = clahe.apply(A), clahe.apply(W)
    cv2.imwrite(path, np.hstack([cv2.cvtColor(A, cv2.COLOR_GRAY2BGR), cv2.cvtColor(W, cv2.COLOR_GRAY2BGR), cv2.merge([b, b, a])]),
                [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    if len(sys.argv) == 3:
        A, B = load(sys.argv[1]), load(sys.argv[2])
        c = compare(A, B)
        print(f"agreeing points {c['agree']} of {c['candidates']} candidates, median residual {c.get('median', float('nan')):.2f} px")
        raise SystemExit
    names = sorted({n for p in PAIRS for n in p})
    img = {n: load(f"{IMG}{n}.jpg", CROP.get(n)) for n in names}
    os.makedirs("../figures", exist_ok=True)
    rows, points, shift = [], [], []
    for a, b in PAIRS:
        c = compare(img[a], img[b])
        z = zones(c, img[a].shape)
        big = max(np.hypot(d[3], d[4]) for d in z)
        rows.append([a, b, "same photograph", c["candidates"], c["agree"], f"{spread(c, img[a].shape):.2f}",
                     f"{c['median']:.2f}", f"{big:.2f}"])
        points += [[a, b, *(f"{v:.1f}" for v in (*p, *q)), f"{np.hypot(*r):.2f}"] for p, q, r in zip(c["P"], c["Q"], c["r"])]
        shift += [[a, b, y + 1, x + 1, n, f"{dx:.2f}", f"{dy:.2f}"] for y, x, n, dx, dy in z]
        overlay(img[a], img[b], c["M"], f"../figures/overlay_{a.split('_')[1]}.jpg")
        print(f"{a:26s} {b:22s} agree {c['agree']:4d} of {c['candidates']:4d}, cover {spread(c, img[a].shape):.0%} of the frame, "
              f"median residual {c['median']:.2f} px, largest zone shift {big:.2f} px")
    control = []
    for a, b in itertools.combinations(names, 2):
        if (a, b) in PAIRS or (b, a) in PAIRS:
            continue
        c = compare(img[a], img[b])
        control.append((c["agree"], spread(c, img[a].shape), a, b))
        rows.append([a, b, "control", c["candidates"], c["agree"], f"{control[-1][1]:.2f}", "", ""])
    control.sort(reverse=True)
    print(f"controls: {len(control)} mismatched pairs, agreeing points: median {int(np.median([x[0] for x in control]))}; the three largest:")
    for n, sh, a, b in control[:3]:
        print(f"   {n} points covering {sh:.1%} of the frame: {a} / {b}")
    for name, head, data in (
            ("match_results", "image_a image_b kind candidates agreeing_points share_of_frame_covered median_residual_px largest_zone_shift_px", rows),
            ("match_points", "image_a image_b xa_px ya_px xb_px yb_px residual_px", points),
            ("match_zones", "image_a image_b row column points median_dx_px median_dy_px", shift)):
        with open(f"../data/{name}.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(head.split())
            w.writerows(data)
