#!/usr/bin/env python3
"""Instagram Graph API helper for texmedia.az and tech.fokus (Orxan's pages).

Tokens are NOT stored here. Each run writes them to ~/.secrets/ig_token_<brand> (chmod 600).

  host   <post_dir_name> <file>...          copy files to posts/<dir>/, commit, push, verify public URLs; prints URLs
  prep   <brand> image    <caption_file> <url>
  prep   <brand> carousel <caption_file> <url1> <url2> ...
  prep   <brand> reel     <caption_file> <video_url> [cover_url]
                                            creates the container, waits until FINISHED, prints creation id
  publish <brand> <creation_id> [HH:MM]     waits until HH:MM Baku time (if given), publishes ONCE, prints permalink
"""
import json, os, subprocess, sys, time, urllib.parse, urllib.request, datetime, shutil

API = "https://graph.facebook.com/v24.0"
IGID = {"texmedia": "17841400775359510", "fokus": "17841451328668690"}
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/emirxanqurbanov1/texmedia-media/main/"
LEDGER = os.path.expanduser("~/.ig_published.json")
BAKU = datetime.timezone(datetime.timedelta(hours=4))


def token(brand):
    p = os.path.expanduser(f"~/.secrets/ig_token_{brand}")
    with open(p) as f:
        return f.read().strip()


def call(method, path, brand, **params):
    params["access_token"] = token(brand)
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    if method == "GET":
        req = urllib.request.Request(url + "?" + data.decode())
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise SystemExit(f"API ERROR {e.code} on {path}: {body}")


def wait_finished(cid, brand, limit=900):
    t0 = time.time()
    while time.time() - t0 < limit:
        s = call("GET", cid, brand, fields="status_code,status").get("status_code")
        if s == "FINISHED":
            return
        if s in ("ERROR", "EXPIRED"):
            st = call("GET", cid, brand, fields="status")
            raise SystemExit(f"CONTAINER {s}: {st}")
        time.sleep(6)
    raise SystemExit("CONTAINER TIMEOUT (not FINISHED)")


def host(dirname, files):
    d = os.path.join(REPO, "posts", dirname)
    os.makedirs(d, exist_ok=True)
    names = []
    for f in files:
        shutil.copy(f, os.path.join(d, os.path.basename(f)))
        names.append(os.path.basename(f))
    g = ["git", "-C", REPO, "-c", "user.name=emirxanqurbanov1",
         "-c", "user.email=emirxanqurbanov1@users.noreply.github.com"]
    subprocess.run(g + ["add", "posts/" + dirname], check=True)
    subprocess.run(g + ["commit", "-q", "-m", f"post {dirname}"], check=True)
    for i in range(3):
        r = subprocess.run(g + ["-c", "push.negotiate=true", "push", "-q", "origin", "HEAD:main"])
        if r.returncode == 0:
            break
        subprocess.run(g + ["pull", "-q", "--rebase", "origin", "main"])
    else:
        raise SystemExit("PUSH FAILED")
    urls = [RAW + f"posts/{dirname}/{n}" for n in names]
    for u in urls:
        for _ in range(20):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30) as r:
                    if r.status == 200:
                        break
            except Exception:
                pass
            time.sleep(5)
        else:
            raise SystemExit(f"URL NOT PUBLIC: {u}")
    print("\n".join(urls))


def prep(brand, kind, capfile, urls):
    ig = IGID[brand]
    cap = open(capfile, encoding="utf-8").read().strip()
    if kind == "image":
        cid = call("POST", f"{ig}/media", brand, image_url=urls[0], caption=cap)["id"]
    elif kind == "carousel":
        kids = []
        for u in urls:
            k = call("POST", f"{ig}/media", brand, image_url=u, is_carousel_item="true")["id"]
            wait_finished(k, brand)
            kids.append(k)
        cid = call("POST", f"{ig}/media", brand, media_type="CAROUSEL",
                   children=",".join(kids), caption=cap)["id"]
    elif kind == "reel":
        p = dict(media_type="REELS", video_url=urls[0], caption=cap, share_to_feed="true")
        if len(urls) > 1:
            p["cover_url"] = urls[1]
        cid = call("POST", f"{ig}/media", brand, **p)["id"]
    else:
        raise SystemExit("kind must be image|carousel|reel")
    wait_finished(cid, brand)
    print(cid)


def publish(brand, cid, at=None):
    led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    if cid in led:
        print("ALREADY PUBLISHED", led[cid]); return
    if at:
        h, m = map(int, at.split(":"))
        now = datetime.datetime.now(BAKU)
        tgt = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if tgt > now:
            time.sleep((tgt - now).total_seconds())
    mid = call("POST", f"{IGID[brand]}/media_publish", brand, creation_id=cid)["id"]
    info = call("GET", mid, brand, fields="permalink,timestamp")
    led[cid] = info
    json.dump(led, open(LEDGER, "w"))
    print(info.get("permalink"), info.get("timestamp"))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(1)
    if a[0] == "host":
        host(a[1], a[2:])
    elif a[0] == "prep":
        prep(a[1], a[2], a[3], a[4:])
    elif a[0] == "publish":
        publish(a[1], a[2], a[3] if len(a) > 3 else None)
    else:
        print(__doc__); sys.exit(1)
