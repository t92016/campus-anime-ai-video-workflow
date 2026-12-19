"""Offline planner and assembler. Run only on trusted local media."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import wave
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def init(folder):
    check(not folder.exists() or not any(folder.iterdir()), "Use a new directory")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "shots").mkdir()
    shutil.copyfile(ROOT / "examples/demo.json", folder / "project.json")
    for template in (ROOT / "templates").glob("*.md"):
        shutil.copyfile(template, folder / template.name)


def stamp(frame, fps):
    seconds, ms = divmod((frame * 1000 + fps // 2) // fps, 1000)
    minutes, sec = divmod(seconds, 60)
    hours, minute = divmod(minutes, 60)
    return f"{hours:02}:{minute:02}:{sec:02},{ms:03}"


def plan(folder):
    cfg = json.loads((folder / "project.json").read_text(encoding="utf-8-sig"))
    fps, width, height = (cfg[k] for k in ("fps", "width", "height"))
    check(type(fps) is int and 1 <= fps <= 120, "Invalid fps")
    check(all(type(x) is int and x > 0 and x % 2 == 0 for x in (width, height)), "Dimensions")
    rows, subs, files, seen = [], [], [], set()
    total = 0
    for shot in cfg["shots"]:
        sid, count = shot["id"], shot["frames"]
        check(re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", sid) and sid.lower() not in seen, "Shot ID")
        seen.add(sid.lower())
        check(type(count) is int and count > 0, sid)
        last = 0
        for cue in shot["cues"]:
            a, b = cue["start"], cue["end"]
            check(type(a) is type(b) is int and last <= a < b <= count, f"{sid} cue timing")
            text = cue["text"].strip()
            check(text and "\n\n" not in text and "\r" not in text and cue["speaker"].strip(), sid)
            subs.append(f"{len(subs)+1}\n{stamp(total+a, fps)} --> {stamp(total+b, fps)}\n{text}\n\n")
            last = b
        rows.append([sid, total, total + count, count])
        files.append(folder / "shots" / (sid + ".mp4"))
        total += count
    check(rows, "No shots")
    mix = folder / "mix.wav"
    missing = [str(p.relative_to(folder)) for p in files + [mix] if not p.is_file()]
    out = folder / "build"
    out.mkdir(exist_ok=True)
    with (out / "timeline.csv").open("w", encoding="utf8", newline="") as f:
        csv.writer(f).writerows([["id", "start", "end_exclusive", "frames"], *rows])
    (out / "film.srt").write_text("".join(subs), encoding="utf8")
    (out / "missing.txt").write_text("\n".join(missing), encoding="utf8")
    print(f"{total} frames, {len(subs)} cues, {len(missing)} missing")
    return cfg, rows, files, mix, out, missing


def verify(file, cfg, count, audio=False):
    metadata = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-of", "json", str(file)]))
    streams = metadata["streams"]
    check(sorted(s["codec_type"] for s in streams) == (["audio", "video"] if audio else ["video"]), file)
    video = next(s for s in streams if s["codec_type"] == "video")
    check(all(video[k] == cfg[k] for k in ("width", "height")), file)
    check(int(video["nb_read_frames"]) == count and Fraction(video["avg_frame_rate"]) == cfg["fps"], file)
    if audio:
        track = next(s for s in streams if s["codec_type"] == "audio")
        check(abs(float(track["duration"]) - count / cfg["fps"]) <= 0.025, file)


def render(folder):
    cfg, rows, files, mix, out, missing = plan(folder)
    check(not missing, "See build/missing.txt")
    total, fps = rows[-1][2], cfg["fps"]
    dest = out / "film.mp4"
    check(not dest.exists(), "Archive prior build/film.mp4 first")
    with wave.open(str(mix), "rb") as wav:
        check(wav.getframerate() == 48000 and wav.getsampwidth() == 2, "Need 48k PCM16")
        check(wav.getnchannels() in (1, 2) and abs(wav.getnframes() * fps - 48000 * total) <= fps, "Mix length or channels")
    cmd = ["ffmpeg", "-v", "error", "-xerror"]
    filters, labels = [], []
    for i, (path, row) in enumerate(zip(files, rows)):
        verify(path, cfg, row[-1])
        cmd.extend(["-i", str(path)])
        filters.append(f"[{i}:v]setsar=1,setpts=PTS-STARTPTS[v{i}]")
        labels.append(f"[v{i}]")
    n = len(files)
    filters.append("".join(labels) + f"concat=n={n}:v=1:a=0,settb=1/{fps},setpts=N[out]")
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        work = Path(tmp) / "film.mp4"
        subprocess.run(cmd + ["-i", str(mix), "-filter_complex", ";".join(filters), "-map", "[out]",
                              "-map", f"{n}:a", "-r", str(fps), "-c:v", "libx264", "-crf", "17",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                              "-movflags", "+faststart", str(work)], check=True)
        verify(work, cfg, total, True)
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(work), "-f", "null", "-"], check=True)
        work.replace(dest)
    digest = hashlib.sha256()
    with dest.open("rb") as media:
        for block in iter(lambda: media.read(1048576), b""):
            digest.update(block)
    (out / "film.sha256").write_text(digest.hexdigest() + "  film.mp4\n", encoding="ascii")
    print("Encoded. Visual and listening QA pending.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = {"init": init, "plan": plan, "render": render}
    parser.add_argument("action", choices=actions)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    folder = args.folder.resolve()
    try:
        check(not folder.is_relative_to(ROOT), "Keep project outside the public repo")
        actions[args.action](folder)
    except (ValueError, KeyError, OSError, wave.Error, subprocess.CalledProcessError) as error:
        parser.error(str(error))
