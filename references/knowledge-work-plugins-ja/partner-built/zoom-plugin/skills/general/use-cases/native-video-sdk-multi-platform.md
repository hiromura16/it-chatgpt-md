# ネイティブビデオSDKマルチプラットフォーム配信

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/native-video-sdk-multi-platform.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/native-video-sdk-multi-platform.md`

# ネイティブビデオSDKマルチプラットフォーム配信

## ゴール

トークンのauth、セッションの動作、およびアップグレードポリシーを整列しながら、Android、iOS、macOS、Unityで1つの製品体験を出荷します。

## チェーンスキル

- [zoom-video-sdk](../../video-sdk/SKILL.ja.md)
- [zoom-video-sdk-android](../../video-sdk/android/SKILL.ja.md)
- [zoom-video-sdk-ios](../../video-sdk/ios/SKILL.ja.md)
- [zoom-video-sdk-macos](../../video-sdk/macos/SKILL.ja.md)
- [zoom-video-sdk-unity](../../video-sdk/unity/SKILL.ja.md)
- [zoom-oauth](../../oauth/SKILL.ja.md)

## おすすめのデリバリーモデル

1. バックエンドトークンサービス契約( `sessionName`、 `userName`、ロール/クレーム)の標準化
2. プラットフォームセッション状態のマシンを一貫して保持(init -> Join -> media -> Leave)。
3. プラットフォームの各リリースをバージョンロックし、ロールアウト前に互換性チェックを実行します。
4. プラットフォームごとにフォールバックされたプランをリネーム/デプレナードした API に維持します。

## 事前計画への失敗モード

- Wrapper/native 機能の不一致(特にUnity)。
- SDK 版を横断するイベント名がドリフトされます。
- トークンクレームは、プラットフォームを1つだけ破る変更を要求します。
- OS リリースごとの攻撃/回帰の違い。

## 出力チェックリスト

- 共有auth/token契約スペック
- プラットフォーム固有のセッションのライフサイクル・ドキュメント
- ロールバックプランでランブックをアップグレードする
- 既知の互換性行列

---

<details>
<summary>原文を開く</summary>

````text
# Native Video SDK Multi-Platform Delivery

## Goal

Ship one product experience across Android, iOS, macOS, and Unity while keeping token auth, session behavior, and upgrade policies aligned.

## Skills to chain

- [zoom-video-sdk](../../video-sdk/SKILL.md)
- [zoom-video-sdk-android](../../video-sdk/android/SKILL.md)
- [zoom-video-sdk-ios](../../video-sdk/ios/SKILL.md)
- [zoom-video-sdk-macos](../../video-sdk/macos/SKILL.md)
- [zoom-video-sdk-unity](../../video-sdk/unity/SKILL.md)
- [zoom-oauth](../../oauth/SKILL.md)

## Recommended delivery model

1. Standardize backend token service contract (`sessionName`, `userName`, role/claims).
2. Keep platform session state machines consistent (init -> join -> media -> leave).
3. Version-lock each platform release and run compatibility checks before rollout.
4. Maintain per-platform fallback plans for renamed/deprecated APIs.

## Failure modes to pre-plan

- Wrapper/native feature mismatch (especially Unity).
- Event naming drift across SDK versions.
- Token claim changes that break only one platform.
- Permission/regression differences per OS release.

## Output checklist

- Shared auth/token contract spec
- Platform-specific session lifecycle docs
- Upgrade runbook with rollback plan
- Known incompatibility matrix
````

</details>
