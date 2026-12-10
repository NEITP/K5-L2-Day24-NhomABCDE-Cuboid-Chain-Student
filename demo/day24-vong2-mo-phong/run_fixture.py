
"""Generate and score a deterministic Day 24 round-2 fixture with synthetic LiDAR."""

import argparse
import csv
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
FRAMES = (5, 15, 25, 35, 45, 55)
AUDIT_FIELDS = (
    "round,lat,frame,box_id,class,tac_gia,nguoi_kiem,luot,ma_loi,muc,"
    "da_sua,nguon_loi,ghi_chu,co_bi_script_co"
).split(",")
QC_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
FRAME_FIELDS = (
    "lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,"
    "bang_chung,nguoi_kiem,nguoi_phan_xu,ghi_chu"
).split(",")


def write_csv(path, records, fields):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def base_boxes(frame, sequence, index):
    specs = (
        ("Car", 9.5, 4.0, 4.50, 1.85, 1.60),
        ("Truck", 21.0, -6.0, 7.00, 2.25, 2.70),
        ("Bus", 36.0, 8.0, 11.00, 2.65, 3.20),
    )
    yaw = 0.04 * (sequence - 3) + 0.02 * index
    return [dict(frame=frame, id=f"SIM_{frame}_{cls}", **{"class": cls}, x=x+0.18*index,
                 y=y+0.15*(sequence-3), z=h/2, l=l, w=w, h=h, yaw=yaw, occluded=0)
            for cls, x, y, l, w, h in specs]


def point_cloud(boxes):
    gx, gy = np.meshgrid(np.arange(0.0, 53.0, 0.40), np.arange(-25.0, 27.0, 0.40))
    ground = np.column_stack((gx.ravel(), gy.ravel(),
                              np.full(gx.size, -0.04), np.full(gx.size, 0.15)))
    points = [ground]
    for box in boxes:
        u,v,z = np.meshgrid(np.linspace(-0.42, 0.42, 19)*box["l"],
                            np.linspace(-0.38, 0.38, 9)*box["w"],
                            np.array([0.46,0.68,0.91])*box["h"])
        c,s = math.cos(box["yaw"]), math.sin(box["yaw"])
        points.append(np.column_stack((box["x"] + (c*u-s*v).ravel(),
                                       box["y"] + (s*u+c*v).ravel(),
                                       z.ravel(), np.full(z.size, 0.65))))
    return np.concatenate(points).astype("<f4")


def in_scope(box):
    return math.hypot(float(box["x"]),float(box["y"])) <= 50.0


def audit_row(lat, box, code, stage, note):
    return dict(round=2, lat=lat, frame=box["frame"], box_id=box["id"],
                **{"class":box["class"]}, tac_gia=f"SIM_T_{lat}", nguoi_kiem=f"SIM_{stage}_{lat}",
                luot=2 if stage=="K1" else 3, ma_loi=code, muc="chinh",
                da_sua=1, nguon_loi="T", ghi_chu=note, co_bi_script_co=1)


def build_fixture(output, vf):
    schedule=[]; audit=[]; samples=[]; frame_checks=[]
    for seq in range(1,6):
        lat=f"L{seq}"
        lidar=vf/f"sequence_{seq:02}"/"lidar"
        lidar.mkdir(parents=True)
        # Keep the frame indexing convention used by load_points. Only the six
        # selected frames in each sequence get an experimental point cloud.
        for j in range(FRAMES[-1]+1):
            if j not in FRAMES:
                np.zeros(4,dtype="<f4").tofile(lidar/f"{j:010}.bin")

        all_frames=[]; reference=[]
        for i,index in enumerate(FRAMES):
            frame=f"s{seq:02}f{index:02}"
            all_frames.append(frame)
            boxes=base_boxes(frame,seq,i)
            point_cloud(boxes).tofile(lidar/f"{index:010}.bin")
            reference.extend(boxes)

        schedule.append(dict(lat=lat, frames=" ".join(all_frames),
                             T=f"SIM_T_{lat}", K1=f"SIM_K1_{lat}", K2=f"SIM_K2_{lat}"))
        authored={box["id"]:dict(box) for box in reference}
        first, second = all_frames[:2]
        car=authored[f"SIM_{first}_Car"]
        truck=authored[f"SIM_{second}_Truck"]
        car["z"]+=0.50
        truck.update(h=5.30,z=2.65)
        ghost=dict(frame=second,id=f"SIM_{second}_E6",**{"class":"Car"},
                   x=13.0,y=18.0,z=0.80,l=4.50,w=1.85,h=1.60,yaw=0.0,occluded=0)
        authored[ghost["id"]]=ghost
        audit.extend((
            audit_row(lat,car,"E2","K1","Mô phỏng: tăng đáy hộp thêm 0,50 m."),
            audit_row(lat,truck,"E3","K1","Mô phỏng: tăng chiều cao Truck lên 5,30 m, giữ đáy."),
            audit_row(lat,ghost,"E6","K1","Mô phỏng: đặt hộp Car ở khu vực chỉ có mặt nền bên dưới."),
        ))
        reference_by_id={box["id"]:box for box in reference}
        reviewed=dict(authored)
        reviewed[car["id"]]=dict(reference_by_id[car["id"]])
        reviewed[truck["id"]]=dict(reference_by_id[truck["id"]])
        reviewed.pop(ghost["id"])
        final=dict(reviewed)
        pairs=(("T",authored),("K1",reviewed),("K2",final))
        for stage,mapping in pairs:
            records=sorted(mapping.values(),key=lambda b:(b["frame"],b["id"]))
            write_csv(output/"snapshots"/f"r2_{lat}_{stage}.csv",records,FIELDS)
        write_csv(output/"reference"/f"synthetic_truth_{lat}.csv",reference,FIELDS)

        for frame in all_frames:
            in_frame=[box for box in reference if box["frame"]==frame and in_scope(box)]
            selected=[in_frame[0],in_frame[2] if frame in (first,second) else in_frame[1]]
            for box in selected:
                samples.append(dict(qc_id=f"SIM-QC-{len(samples)+1:03}",lat=lat,frame=frame,box_id=box["id"],
                                    **{"class":box["class"]},dist_m=f"{math.hypot(box['x'],box['y']):.2f}",
                                    dung_sai="dat_mo_phong",ma_loi="",muc="",rule_id="",ambiguous_pending="no",
                                    ghi_chu="Ca mô phỏng, hình học khớp đáp án tổng hợp."))
            frame_checks.append(dict(lat=lat,frame=frame,finding_id=f"SIM-FR-{frame}",trang_thai="da_quet_mo_phong",
                                     **{"class":""},dist_m="",ma_loi="",muc="",rule_id="",
                                     bang_chung="Cùng ID và hình học với đáp án tổng hợp ở frame này.",
                                     nguoi_kiem="SIM_QC",nguoi_phan_xu="",ghi_chu="So toàn bộ 3 hộp so với đáp án."))

    write_csv(output/"schedule_r2.csv",schedule,["lat","frames","T","K1","K2"])
    write_csv(output/"audit_log_r2.csv",audit,AUDIT_FIELDS)
    write_csv(output/"qc5.csv",samples,QC_FIELDS)
    write_csv(output/"qc5-frames.csv",frame_checks,FRAME_FIELDS)
    return schedule,samples,frame_checks


def verify_final(output,schedule,samples,frame_checks):
    actual={}
    for portion in schedule:
        lat=portion["lat"]
        refs={r["id"]:r for r in read_csv(output/"reference"/f"synthetic_truth_{lat}.csv")}
        final={r["id"]:r for r in read_csv(output/"snapshots"/f"r2_{lat}_K2.csv")}
        assert final==refs and len(final)==18
        assert {r["frame"] for r in final.values()}==set(portion["frames"].split())
        actual.update(final)
    assert len(actual)==90
    assert len(samples)==len({row["box_id"] for row in samples})==60
    assert all(sum(row["lat"]==portion["lat"] for row in samples)==12 for portion in schedule)
    assert len(frame_checks)==len({row["frame"] for row in frame_checks})==30
    assert all(row["box_id"] in actual for row in samples)
    assert any(float(row["dist_m"])>30 and row["class"] in {"Truck","Bus"} for row in samples)
    trap_frames={portion["frames"].split()[0] for portion in schedule}
    assert sum(row["frame"] in trap_frames for row in samples)==10


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    (out/"snapshots").mkdir()
    (out/"reference").mkdir()
    repo=Path(__file__).resolve().parents[2]
    with TemporaryDirectory(prefix="day24-r2-synthetic-") as temp:
        schedule,samples,frame_checks=build_fixture(out,Path(temp))
        subprocess.run([sys.executable,str(repo/"scripts/script_eval.py"),str(repo/"ket-qua/checks.py"),
                        str(out/"audit_log_r2.csv"),"--snapshots",str(out/"snapshots"),
                        "--schedule",str(out/"schedule_r2.csv"),"--data-vf",temp,"--round","2","--guideline","v0",
                        "--flags-out",str(out/"flags_eval_r2.csv"),"--out",str(out/"script_eval_r2.json")],
                       check=True)
        verify_final(out,schedule,samples,frame_checks)
    metrics=json.loads((out/"script_eval_r2.json").read_text(encoding="utf-8"))
    assert metrics["khop"]==metrics["audit_so_duoc"]==metrics["co"]==15
    assert metrics["recall"]==metrics["precision_toi_thieu"]==1.0
    print("Synthetic round 2: 15/15 recall, 15/15 precision; 90/90 reference boxes restored.")


if __name__=="__main__":
    main()
