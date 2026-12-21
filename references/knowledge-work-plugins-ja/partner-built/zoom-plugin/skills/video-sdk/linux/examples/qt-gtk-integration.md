# Qt/GTKインテグレーション(Linux)

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/examples/qt-gtk-integration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/examples/qt-gtk-integration.md`

# Qt/GTKインテグレーション(Linux)

ネイティブUIアプリの場合:

- SDK init/join をアプリライフサイクルに統合
- ウィンドウ表面にビデオをレンダリングする
- 慎重にねじるハンドル

Linux SDK を既存のネイティブデスクトップ UI に埋め込むときにこのパターンを使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Qt/GTK Integration (Linux)

For native UI apps:

- integrate SDK init/join into your app lifecycle
- render video into your window surface
- handle threading carefully

Use this pattern when you are embedding the Linux SDK into an existing native desktop UI.
````

</details>
