#!/usr/bin/env python3
"""
yt_thumbs.py: sets the chart thumbnail on videos already on YouTube, without uploading them again (founder, Dec 15,
2026: thumbnails always show the chart; fix earlier uploads only where no re-upload is needed).

  python3 tools/distribute/yt_thumbs.py STATE_DIR        every YouTube record in the distribution log without a chart thumbnail

Run by .github/workflows/youtube-thumbnails.yml (workflow_dispatch). Uses the same token as the publisher; thumbnails.set
works with the youtube.upload scope once the channel may use custom thumbnails. Prints one line per video.
"""
import glob, json, os, sys, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import platforms as P, postqueue as q


def main(state):
    import requests
    tok = P._check(requests.post('https://oauth2.googleapis.com/token', timeout=P.TIMEOUT, data={
        'client_id': P._env('YOUTUBE_CLIENT_ID'), 'client_secret': P._env('YOUTUBE_CLIENT_SECRET'),
        'refresh_token': P._env('YOUTUBE_REFRESH_TOKEN'), 'grant_type': 'refresh_token'})).json()['access_token']
    for rec_path in sorted(glob.glob(os.path.join(state, 'posts', '*', 'youtube.json'))):
        rec = json.load(open(rec_path))
        pid = os.path.basename(os.path.dirname(rec_path))
        d = os.path.join(q.QUEUE, pid)
        if rec.get('status') != 'posted' or rec.get('thumbnail') == 'chart' or not os.path.isfile(os.path.join(d, 'post.toml')):
            continue
        data = tomllib.load(open(os.path.join(d, 'post.toml'), 'rb'))
        for vid_id in rec.get('ids', []):
            res = P.youtube_thumbnail(tok, vid_id, d, data.get('video'), data.get('source'))
            print(f'{pid} {vid_id}: {res}')


if __name__ == '__main__':
    main(sys.argv[1])
