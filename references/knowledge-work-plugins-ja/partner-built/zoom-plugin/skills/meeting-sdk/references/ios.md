# 会議SDK(iOS)ポインタ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/ios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/ios.md`

# 会議SDK(iOS)ポインタ

このページはiOS Meeting SDK の質問のクイックスタートポイントとして、より深い iOS リファレンスに潜入する前に使用してください。

詳細はこちら:
- [../ios/SKILL.md](../ios/SKILL.ja.md)

## 共通のフォーラムの質問

- iOS Meeting SDK の初期化方法は?
- カメラ/マイクに必要な権限/資格は何ですか?
- UIとデフォルトUIをカスタマイズするにはどうすればよいですか?

## 実践的な指導

- 基本のjoin/startが動作するまで、デフォルトUIで起動します。
- カメラ/マイクの許可フローを確認します。
- 参加失敗をデバッグするとき、キャプチャ:
  - SDKバージョン
  - init/join の戻りコード
  - 会議番号対UUID混乱
- [../ios/references/ios-reference-map.md](../ios/references/ios-reference-map.md) を使用して、ラッパー/サンプルのパーソナリティを想定する前に、現在の API 表面を確認します。

## とりあえず

- `android.md` Android 等価について
- `authorization.md` および `signature-playbook.md` プラットフォーム間で共有されたauth/signatureの概念のために。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK (iOS) Pointers

Use this page as a quick starting point for iOS Meeting SDK questions before diving into the deeper iOS references.

Start here:
- [../ios/SKILL.md](../ios/SKILL.md)

## Common Forum Questions

- How do I initialize the iOS Meeting SDK?
- What permissions/entitlements do I need for camera/mic?
- How do I customize UI vs default UI?

## Practical Guidance

- Start with default UI until basic join/start works.
- Confirm camera/mic permission flows.
- When debugging join failures, capture:
  - SDK version
  - init/join return codes
  - meeting number vs meeting UUID confusion
- Use [../ios/references/ios-reference-map.md](../ios/references/ios-reference-map.md) to confirm current API surface before assuming wrapper/sample parity.

## Next

- `android.md` for Android equivalents.
- `authorization.md` and `signature-playbook.md` for auth/signature concepts shared across platforms.
````

</details>
