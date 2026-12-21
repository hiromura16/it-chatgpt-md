# バージョンアップと互換性のノート

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/references/versioning-and-compatibility.md`

# バージョンアップと互換性のノート

## 最小バージョンの執行

- Zoomレンズは、SDKの最小バージョンを四半期ごとに強化します。
- 強化窓は、事前の通知で発表されます。
- コードが変更されていない場合でも、古いSDKは生産で機能を停止することができます。

## 実践的な政策

1. 実行時にSDKバージョンを追跡します。
2. スケジュールされたアップグレードの年を継続します。
3. 重要なフローをすべてのリリースで検証します。
- launch/init
- エンゲージメントイベント
- チャネルの開いた/閉鎖
- 再結合(モバイル)

## 既知の漂流パターン

- ドキュメントと生成された参照の間の API 形状のドリフト。
- 古いメソッドのシグネチャを示すレガシースニペット。
- 製品の表面とイベントのネーミング/スタイルの違い。
- 後方互換性のために保存された非推奨コールバックが、新しい署名に置き換えられます。

## iOS のノートできない非推奨

- `onService:error:detail:` 廃止予定
- プレパー `onService:error:detail:description:`

## スマートエンベッドバージョンノート

- スマートエンベッドv3は、ドキュメントのフォワードパスです。
- 口座がまだ古い埋め込み行動を持っている場合、バージョンゲートの統合コードを維持します。

## 防御的な設計

- それらを呼び出しる前に、機能が検出されたメソッド/イベント。
- ドメインモデルとSDKペイロードのアダプタを保管してください。
- 任意分野についてのハードコーディングの仮定を避けて下さい。

---

<details>
<summary>原文を開く</summary>

````text
# Versioning and Compatibility Notes

## Minimum Version Enforcement

- Zoom enforces SDK minimum versions quarterly.
- Enforcement windows are announced with advance notice.
- Older SDKs can stop functioning in production even if code has not changed.

## Practical Policy

1. Track SDK version in runtime telemetry.
2. Maintain a scheduled upgrade cadence.
3. Validate critical flows every release:
- launch/init
- engagement events
- channel open/close
- rejoin (mobile)

## Known Drift Patterns

- API shape drift between docs and generated references.
- Legacy snippets showing old method signatures.
- Event naming/style differences between product surfaces.
- Deprecated callbacks preserved for backward compatibility but replaced in newer signatures.

## iOS Notable Deprecation

- `onService:error:detail:` is deprecated.
- Prefer `onService:error:detail:description:`.

## Smart Embed Version Note

- Smart Embed v3 is the forward path in docs.
- Maintain version-gated integration code if your account still has older embed behavior.

## Defensive Design

- Feature-detect methods/events before calling them.
- Keep adapters between your domain model and SDK payloads.
- Avoid hard-coding assumptions about optional fields.

````

</details>
