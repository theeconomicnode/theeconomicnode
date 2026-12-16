---
title: Bitcoin Economics feed
emoji: 📈
colorFrom: yellow
colorTo: gray
sdk: docker
app_port: 7860
pinned: false
license: mit
short_description: Server for the Bluesky feed "Bitcoin Economics"
---

# Bitcoin Economics: a Bluesky custom feed

The server behind the Bluesky feed **Bitcoin Economics** by [The Economic Node](https://theeconomicnode.com/): recent
posts, by anyone, about Bitcoin as an economic system (money, payments, fees, saving, adoption, research). No price
talk, trading or altcoins. The post list is rebuilt automatically every 30 minutes from public Bluesky posts; this
server only hands it to Bluesky. It keeps no record of who asks.

Source and rules: `tools/distribute/bsky_feed.py` and `distribution/bluesky-feed.toml` in
[github.com/theeconomicnode/theeconomicnode](https://github.com/theeconomicnode/theeconomicnode). Code: MIT.
