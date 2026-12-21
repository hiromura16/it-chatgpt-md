# 予期しないと矛盾するノート

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/troubleshooting/deprecated-and-contradictions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/troubleshooting/deprecated-and-contradictions.md`

# 予期しないと矛盾するノート

分析されたパッケージ/ソースアーティファクトから観察:

1. 参照 URL 命名の一貫性
- パッケージ README 参照 `react-native/annotated.html` 完全な API リストでは、現在の型参照のエントリポイントが `modules.html` .
- ドキュメントとして、バージョン間での矛盾をルーティングする。

2. SDKとビデオSDKの単語をドキュメントで共有する一貫性
- 生成された React ネイティブ ドキュメントには、従来の Video SDK バージョンに基づいてミーティング SDK のラッパーがいるという単語が含まれている。
- これにより、Wordingの問題が考えられるドキュメントとして扱います。SDKパッケージ/バージョン互換性のドキュメントを会議するための実装を一直線に整列します。

3. UXとAPIの形状ミスマッチ例
- UI の例では「パスワードのオプション」がプロンプトされますが、パスワードが空の場合にコードブロックが結合します。
- Wrapper 型は、オプション `password` ; 実行時間動作がミーティング構成に依存します。

4. アンドロイドブリッジの豊饒
- `updateMeetingSetting` 分割前の堅牢なnullチェックなしで`config.getString("language")`を使用します。
- 不足している言語/無効な言語を渡せば、クラッシュするか、または投げることができます。

5. イベントモデルの制限
- Androidブリッジにはエミッタ配管が搭載されていますが、空にサポートするイベントセットも含まれています。
- カスタマイズなしでネイティブイベントのカバレッジでパシティを想定しないでください。

6. デモのドキュメントでバージョン/ツールチェーンの洞窟
- デモノートには、バージョン・コンディションの設定(例:前- `6.4.5` のアーティファクト処理)と非Expo制限が含まれます。
- アップグレード中に偽の仮定を避けるためにバージョンスコープをインテグレーションガイドにしておく。

---

<details>
<summary>原文を開く</summary>

````text
# Deprecated and Contradictions Notes

Observed from analyzed package/source artifacts:

1. Reference URL naming inconsistency
- Package README references `react-native/annotated.html` for full API list, while current typed reference entrypoint is `modules.html`.
- Treat this as documentation routing inconsistency across versions.

2. Meeting SDK vs Video SDK wording inconsistency in docs
- Crawled React Native docs include wording that the Meeting SDK wrapper is based on the native Video SDK version.
- Treat this as a likely docs wording issue; align implementation to Meeting SDK package/version compatibility docs.

3. Example UX vs API shape mismatch
- Example UI prompts "Password Optional" but code blocks join if password is empty.
- Wrapper type allows optional `password`; runtime behavior depends on meeting config.

4. Android bridge fragility
- `updateMeetingSetting` uses `config.getString("language")` without robust null checks before split.
- Passing missing/invalid language can crash or throw.

5. Event model limitations
- Android bridge includes emitter plumbing but empty supported event set.
- Do not assume parity with native event coverage without custom extension.

6. Version/toolchain caveat in demo docs
- Demo notes include version-conditional setup (for example pre-`6.4.5` artifact handling) and non-Expo limitation.
- Keep integration guides version-scoped to avoid false assumptions during upgrades.
````

</details>
