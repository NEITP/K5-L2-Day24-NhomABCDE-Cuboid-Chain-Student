"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Day 24 · NhomABCDE · Script lead: Trần Đình Quang Vinh (feat/script-vinh)
Gốc từ scripts/checks_starter.py (3 luật mẫu: R_DAY, R_SIZE, R_PTS).
Yêu cầu T4: bổ sung thêm ít nhất 3 hàm rule_* nữa (tổng >= 6 luật).
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
VF_GROUND_Z_MIN = -4.0
MIN_FOOTPRINT_COVERAGE = 0.5
GUIDELINE_RADIUS = {"v0": 50.0, "v1": 30.0}
LARGE_VEHICLES = {"Car", "Truck", "Bus"}
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes, *, guideline="v0"):
        self.points = points
        self.boxes = boxes
        self.guideline = guideline

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[:, 2]
        near_box = (u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w))
        # VF can contain clusters of returns well below the road in LiDAR coordinates.
        z = z[near_box & (z > VF_GROUND_Z_MIN) & np.isfinite(z)]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        tolerance = 0.15
        if self.guideline == "v1":
            tolerance = 0.05 if cls in LARGE_VEHICLES else 0.10
        return tuple((low * (1 - tolerance), high * (1 + tolerance)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


# --- 3 luật starter mặc định ---

def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def _bev_corners(box):
    half_l, half_w = box["l"] / 2, box["w"] / 2
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return np.array([(-half_l, -half_w), (half_l, -half_w),
                     (half_l, half_w), (-half_l, half_w)]) @ np.array(
                         [[c, s], [-s, c]]) + [box["x"], box["y"]]


def _side(edge, offset):
    return edge[0] * offset[1] - edge[1] * offset[0]


def _bev_iou(box, other):
    polygon = list(_bev_corners(box))
    clip = _bev_corners(other)
    for start, end in zip(clip, np.roll(clip, -1, axis=0)):
        edge = end - start
        if not polygon:
            return 0.0
        previous = polygon[-1]
        d_previous = _side(edge, previous - start)
        clipped = []
        for current in polygon:
            d_current = _side(edge, current - start)
            if (d_current >= 0) != (d_previous >= 0):
                clipped.append(previous + (current - previous) *
                               (d_previous / (d_previous - d_current)))
            if d_current >= 0:
                clipped.append(current)
            previous, d_previous = current, d_current
        polygon = clipped
    if len(polygon) < 3:
        return 0.0
    xy = np.asarray(polygon)
    xy -= xy[0].copy()
    area = abs(np.dot(xy[:, 0], np.roll(xy[:, 1], -1))
               - np.dot(xy[:, 1], np.roll(xy[:, 0], -1))) / 2
    area = min(area, box["l"] * box["w"], other["l"] * other["w"])
    return area / (box["l"] * box["w"] + other["l"] * other["w"] - area)


def rule_overlap(box, ctx):
    radius = math.hypot(box["l"], box["w"]) / 2
    for other in ctx.boxes:
        if other["id"] == box["id"]:
            continue
        distance = math.hypot(other["x"] - box["x"], other["y"] - box["y"])
        if distance >= radius + math.hypot(other["l"], other["w"]) / 2:
            continue
        vertical_distance = abs(other["z"] - box["z"])
        if vertical_distance < (other["h"] + box["h"]) / 2 and _bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_ground_ghost(box, ctx):
    ground = ctx.ground_z(box)
    points = ctx.points_in_box(box)
    if ground is None:
        return []
    if ctx.guideline == "v1":
        if len(points) < 5:
            return []
        height = points[:, 2] - ground
        near_ground = np.mean(height <= 0.22) >= 0.85
        return ["E6"] if near_ground and np.percentile(height, 90) < 0.30 else []
    if len(points) < 12:
        return []
    close_to_ground = np.abs(points[:, 2] - ground) <= 0.15
    return ["E6"] if np.mean(close_to_ground) > 0.85 else []


def _above_ground_points(box, ctx):
    points = ctx.points_in_box(box)
    ground = ctx.ground_z(box)
    if ground is None:
        return points[:0]
    return points[points[:, 2] > ground + 0.15]


def _covered_footprint(box, xy):
    dx, dy = (xy - [box["x"], box["y"]]).T
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    local_xy = np.column_stack((c * dx + s * dy, -s * dx + c * dy))
    low, high = np.percentile(local_xy, (5, 95), axis=0)
    if np.any(high - low < MIN_FOOTPRINT_COVERAGE * np.array([box["l"], box["w"]])):
        return None
    return low, high


def rule_yaw_align(box, ctx):
    if box["cls"] not in LARGE_VEHICLES or box["occluded"]:
        return []
    xy = _above_ground_points(box, ctx)[:, :2]
    if len(xy) < 20 or _covered_footprint(box, xy) is None:
        return []
    eigvals, eigvecs = np.linalg.eigh(np.cov(xy, rowvar=False))
    if eigvals[1] < 0.1 or eigvals[1] < 2 * eigvals[0]:
        return []
    heading = np.array([math.cos(box["yaw"]), math.sin(box["yaw"])])
    # PCA identifies an axis, so opposite directions are indistinguishable.
    return ["E1"] if abs(eigvecs[:, 1] @ heading) < math.cos(math.radians(30)) else []


def rule_center_shift(box, ctx):
    if box.get("occluded"):
        return []
    xy = ctx.points_in_box(box)[:, :2]
    if len(xy) < 10:
        return []
    bounds = _covered_footprint(box, xy)
    if bounds is None:
        return []
    low, high = bounds
    return ["E7"] if np.linalg.norm((low + high) / 2) > 0.30 else []


def load_snapshot(path, *, guideline="v0"):
    boxes = {}
    seen = set()
    radius = GUIDELINE_RADIUS[guideline]
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= radius:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    parser.add_argument("--guideline", choices=GUIDELINE_RADIUS,
                        help="Mặc định v1 cho r2_*.csv, v0 cho các bản khác")
    parser.add_argument("--ground-out", type=Path, help="Ghi kiểm tra mục tiêu đáy 0,20 m cho từng hộp")
    args = parser.parse_args()
    guideline = args.guideline or ("v1" if args.snapshot.name.startswith("r2_") else "v0")
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot, guideline=guideline)
        flags = []
        ground_rows = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows, guideline=guideline)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
                if args.ground_out:
                    ground = ctx.ground_z(box)
                    gap = None if ground is None else box["z"] - box["h"] / 2 - ground
                    state = "chua_do_duoc" if gap is None else ("dat" if abs(gap) <= 0.20 else "kiem_lai")
                    ground_rows.append((frame, box["id"], gap, state))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    if args.ground_out:
        with args.ground_out.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(("frame", "box_id", "ground_gap_m", "target_0_20m"))
            writer.writerows(ground_rows)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
