# 一般的なドリフトとブレイク

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/troubleshooting/common-drift-and-breaks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/troubleshooting/common-drift-and-breaks.md`

# 一般的なドリフトとブレイク

## 症状:エンゲージメントコンテキストミス

同様に原因:
- コンタクトセンターのコンテキストではアプリが動作しません。
- SDK の機能が欠如する `config`
- アイデンティティ/コンテキストトークンパスは不完全です。

チェック:
1. 実行中のコンテキストを確認します。
2. 確認機能には、エンゲージメント API/events が含まれます。
3. アプリマニフェストと機能トグルを確認します。

## 症状:キャンペーンSDK法スロー

同様に原因:
- `zoomCampaignSdk:ready` 前のメソッドを呼び出します。
- 無効な API キーまたは欠落したキャンペーン設定。
- スクリプトは CSP/ad-blockers/tag-manager パスでブロックされます。

チェック:
1. メソッド呼び出しの前に準備ゲートを追加します。
2. キー/env とスクリプト URL を検証します。
3. CSP/domain の有効化により、リストが許可されます。

## 症状:ネイティブサービスが応答しない

同様に原因:
- 遅すぎるとSDKの初期処理が実行されます。
- 間違ったチャンネル項目 ( `entryId` 対 `apiKey` 不一致).
- サービスの開始後にリスナー/デリゲートを添付。

チェック:
1. アプリのライフサイクルで初期に init を移動します。
2. アイテム/チャネルのペアリングを検証します。
3. リスナーを登録する `fetchUI` .

## 症状:フローの失敗を繰り返します

同様に原因:
- ディープリンクスキーム/ホストの不一致。
- URL または web の中継ページを構成しないで再結合します。
- アプリのライフサイクルは初期化されていないホック/コンテキストを削減します。

チェック:
1. プラットフォーム URL/deep リンクの設定を確認します。
2. 管理者が再結合設定を確認します。
3. 再結合されたハンドラの配線を確認します。

## 症状: リリース後に行動が変更される

同様に原因:
- 最小バージョンの執行日が到達しました。
- 廃止されたコールバックを削除または変更。
- チャンネル動作の新規 SDK のデフォルト。

チェック:
1. SDKバージョンを制作確認
2. 変更ログ/非推奨のメモを見直します。
3. アダプターガードをオプションフィールド/メソッドに追加します。

---

<details>
<summary>原文を開く</summary>

````text
# Common Drift and Breaks

## Symptom: Engagement Context Missing

Likely causes:
- App is not running in Contact Center context.
- Missing SDK capabilities in `config`.
- Identity/context token path is incomplete.

Checks:
1. Confirm running context.
2. Confirm capabilities include engagement APIs/events.
3. Confirm app manifest and feature toggles.

## Symptom: Campaign SDK Methods Throw

Likely causes:
- Calling methods before `zoomCampaignSdk:ready`.
- Invalid API key or missing campaign configuration.
- Script blocked by CSP/ad-blockers/tag-manager path.

Checks:
1. Add ready gate before method calls.
2. Validate key/env and script URL.
3. Validate CSP/domain allow lists.

## Symptom: Native Service Not Responding

Likely causes:
- SDK init executed too late.
- Wrong channel item (`entryId` vs `apiKey` mismatch).
- Listeners/delegates attached after service start.

Checks:
1. Move init earlier in app lifecycle.
2. Validate item/channel pairing.
3. Register listeners before `fetchUI`.

## Symptom: Rejoin Flow Fails

Likely causes:
- Deep link scheme/host mismatch.
- Rejoin URL or web relay page not configured.
- App lifecycle hooks/context not initialized.

Checks:
1. Verify platform URL/deep link configuration.
2. Verify admin rejoin settings.
3. Verify rejoin handler wiring.

## Symptom: Behavior Changed After Release

Likely causes:
- Minimum version enforcement date reached.
- Deprecated callback removed or changed.
- New SDK defaults in channel behavior.

Checks:
1. Confirm SDK version in production.
2. Review changelog/deprecation notes.
3. Add adapter guards for optional fields/methods.

````

</details>
