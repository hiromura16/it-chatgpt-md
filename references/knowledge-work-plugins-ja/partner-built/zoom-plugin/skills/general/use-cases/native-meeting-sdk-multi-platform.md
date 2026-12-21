# ネイティブミーティングSDKマルチプラットフォーム配信

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/native-meeting-sdk-multi-platform.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/native-meeting-sdk-multi-platform.md`

# ネイティブミーティングSDKマルチプラットフォーム配信

複数のネイティブスタック(Android、iOS、macOS、Unreal)を横断して同じ埋め込まれたミーティング製品の機能を必要とするときにこのフローを使用して、動作とauthパターンを一貫して維持します。

## 使用する場面

- 複数のネイティブクライアントにセットされた共有ミーティング機能の発送を承ります。
- プラットフォーム全体で一貫したauth/signatureとロールポリシーが必要です。
- プラットフォームごとにバージョン・ドリフトガードレールとステージ付きロールアウトチェックが必要です。

## スキルチェーン

1. [meeting-sdk](../../meeting-sdk/SKILL.ja.md)
2. [meeting-sdk/android](../../meeting-sdk/android/SKILL.ja.md)
3. [meeting-sdk/ios](../../meeting-sdk/ios/SKILL.ja.md)
4. [meeting-sdk/macos](../../meeting-sdk/macos/SKILL.ja.md)
5. [meeting-sdk/unreal](../../meeting-sdk/unreal/SKILL.ja.md)
6. [oauth(オウス)](../../oauth/SKILL.ja.md)

## 典型的な流れ

1. サーバ側の署名とロールポリシーを一度に標準化します。
2. 各プラットフォームでデフォルトUIのjoin/startベースラインを検証します。
3. ベースラインのパーティー後にプラットフォーム固有のカスタムUI機能を追加してください。
4. バージョン行列を維持し、リリース前にプラットフォームごとにアップグレードチェックを実行します。
5. ラップパーのドキュメント、パッケージアーティファクト、APIリファレンス間の矛盾を追跡します。

## 参考資料

- [SDK ルートスキルのミーティング](../../meeting-sdk/SKILL.ja.md)
- [アンドロイドの参照マップ](../../meeting-sdk/android/references/android-reference-map.md)
- [iOS リファレンスマップ](../../meeting-sdk/ios/references/ios-reference-map.md)
- [macOSリファレンスマップ](../../meeting-sdk/macos/references/macos-reference-map.md)
- [Unreal リファレンスマップ](../../meeting-sdk/unreal/references/unreal-reference-map.md)

---

<details>
<summary>原文を開く</summary>

````text
# Native Meeting SDK Multi-Platform Delivery

Use this flow when you need the same embedded meeting product capability across multiple native stacks (Android, iOS, macOS, Unreal) while keeping behavior and auth patterns consistent.

## When to Use

- You are shipping a shared meeting feature set across multiple native clients.
- You need consistent auth/signature and role policy across platforms.
- You need version-drift guardrails and staged rollout checks per platform.

## Skill Chain

1. [meeting-sdk](../../meeting-sdk/SKILL.md)
2. [meeting-sdk/android](../../meeting-sdk/android/SKILL.md)
3. [meeting-sdk/ios](../../meeting-sdk/ios/SKILL.md)
4. [meeting-sdk/macos](../../meeting-sdk/macos/SKILL.md)
5. [meeting-sdk/unreal](../../meeting-sdk/unreal/SKILL.md)
6. [oauth](../../oauth/SKILL.md)

## Typical Flow

1. Standardize server-side signing and role policy once.
2. Validate default UI join/start baseline on each platform.
3. Add platform-specific custom UI features only after baseline parity.
4. Maintain a version matrix and run upgrade checks per platform before release.
5. Track contradictions between wrapper docs, package artifacts, and API references.

## References

- [Meeting SDK Root Skill](../../meeting-sdk/SKILL.md)
- [Android Reference Map](../../meeting-sdk/android/references/android-reference-map.md)
- [iOS Reference Map](../../meeting-sdk/ios/references/ios-reference-map.md)
- [macOS Reference Map](../../meeting-sdk/macos/references/macos-reference-map.md)
- [Unreal Reference Map](../../meeting-sdk/unreal/references/unreal-reference-map.md)
````

</details>
