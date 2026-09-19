#!/usr/bin/env python3
"""
pull_metrics.py — the vault's post-performance puller.

One job: given handles, fetch every recent post's real numbers from Instagram and
TikTok and write a dated JSON snapshot. Nothing else. Analysis happens in the
campaign-loop skill, not here.

Usage:
  python3 _system/tools/pull_metrics.py --ig handle1,handle2 --tt handle3 \
      --out projects/<project>/metrics/<date>.json

Requires SCRAPECREATORS_API_KEY in ~/.config/last30days/.env  (see Tool-Registry.md)
"""
import argparse, json, os, sys, datetime, urllib.request, urllib.parse

ENV = os.path.expanduser("~/.config/last30days/.env")
BASE = "https://api.scrapecreators.com"


def token():
    if os.environ.get("SCRAPECREATORS_API_KEY"):
        return os.environ["SCRAPECREATORS_API_KEY"]
    with open(ENV) as f:
        for line in f:
            if line.startswith("SCRAPECREATORS_API_KEY"):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("no SCRAPECREATORS_API_KEY found")


def get(path, params, tok):
    url = f"{BASE}{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"x-api-key": tok})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        return {"_error": str(e)}


def ig_profile(handle, tok):
    d = get("/v1/instagram/profile", {"handle": handle}, tok)
    u = d.get("data", {}).get("user", d.get("user", d))
    if not isinstance(u, dict):
        return {}
    return {
        "followers": u.get("follower_count") or (u.get("edge_followed_by") or {}).get("count"),
        "posts": u.get("media_count") or (u.get("edge_owner_to_timeline_media") or {}).get("count"),
    }


def ig_reels(handle, tok):
    d = get("/v1/instagram/user/reels", {"handle": handle}, tok)
    out = []
    for item in d.get("items", []) or []:
        m = item.get("media", item)          # gotcha: items wrap in "media"
        if not isinstance(m, dict):
            continue
        out.append({
            "platform": "instagram", "handle": handle, "kind": "reel",
            "code": m.get("code"),
            "url": f"https://instagram.com/reel/{m.get('code')}",
            "taken_at": m.get("taken_at"),
            "date": ts(m.get("taken_at")),
            "caption": ((m.get("caption") or {}) or {}).get("text", "")[:800],
            "plays": m.get("play_count") or m.get("ig_play_count"),
            "likes": m.get("like_count"),
            "comments": m.get("comment_count"),
        })
    return out


def tt_profile(handle, tok):
    d = get("/v1/tiktok/profile", {"handle": handle}, tok)
    st = (d.get("stats") or {})
    return {"followers": st.get("followerCount")}


def tt_videos(handle, tok):
    d = get("/v3/tiktok/profile/videos", {"handle": handle, "sort_by": "latest"}, tok)
    out = []
    for a in d.get("aweme_list", []) or []:
        st = a.get("statistics", {}) or {}
        out.append({
            "platform": "tiktok", "handle": handle, "kind": "video",
            "code": a.get("aweme_id"),
            "url": f"https://tiktok.com/@{handle}/video/{a.get('aweme_id')}",
            "taken_at": a.get("create_time"),
            "date": ts(a.get("create_time")),
            "caption": (a.get("desc") or "")[:800],
            "plays": st.get("play_count"),
            "likes": st.get("digg_count"),
            "comments": st.get("comment_count"),
            "shares": st.get("share_count"),
        })
    return out


def ts(v):
    try:
        return datetime.datetime.utcfromtimestamp(int(v)).strftime("%Y-%m-%d")
    except Exception:
        return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ig", default="")
    p.add_argument("--tt", default="")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    tok = token()

    snap = {"pulled_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "accounts": {}, "posts": []}

    for h in [x.strip() for x in a.ig.split(",") if x.strip()]:
        snap["accounts"][f"ig:{h}"] = ig_profile(h, tok)
        posts = ig_reels(h, tok)
        snap["posts"] += posts
        print(f"ig:{h} -> {len(posts)} reels", file=sys.stderr)

    for h in [x.strip() for x in a.tt.split(",") if x.strip()]:
        snap["accounts"][f"tt:{h}"] = tt_profile(h, tok)
        posts = tt_videos(h, tok)
        snap["posts"] += posts
        print(f"tt:{h} -> {len(posts)} videos", file=sys.stderr)

    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w") as f:
        json.dump(snap, f, indent=1)
    print(f"wrote {a.out} ({len(snap['posts'])} posts)")


if __name__ == "__main__":
    main()
