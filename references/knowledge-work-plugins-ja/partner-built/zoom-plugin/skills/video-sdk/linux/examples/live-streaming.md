# ライブストリーミング(Linux)

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/examples/live-streaming.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/examples/live-streaming.md`

# ライブストリーミング(Linux)

典型的なパターン:

- 生のオーディオ/ビデオをキャプチャ
- 必要に応じてmux/encode
- RTMP/WebRTC の宛先にプッシュ

キャプチャしたセッションメディアを外部のライブストリーミング先へ中継する必要がある場合は、このパターンを使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Live Streaming (Linux)

Typical pattern:

- capture raw audio/video
- mux/encode as needed
- push to RTMP/WebRTC destination

Use this pattern when you need to relay captured session media to an external live-streaming destination.
````

</details>
