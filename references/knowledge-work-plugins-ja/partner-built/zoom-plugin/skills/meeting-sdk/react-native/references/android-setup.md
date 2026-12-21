# Android セットアップノート

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/android-setup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/android-setup.md`

# Android セットアップノート

SDKパッケージ例からの代表者の依存関係:

``````text
implementation('us.zoom.meetingsdk:zoomsdk:6.7.2')
``````

その他の観察された設定の詳細:

- Java/Kotlin ターゲット 17 のサンプルで。
- Wrapper は、多くの `JoinMeetingOptions`/ `StartMeetingOptions` フラグをマップします。
- `language` 設定は、ネイティブブリッジで消費されます `updateMeetingSetting` .

常にアプリの認証を RN/Gradle/Kotlin 互換性のマトリックス。

---

<details>
<summary>原文を開く</summary>

````text
# Android Setup Notes

Representative dependency from SDK package example:

```gradle
implementation('us.zoom.meetingsdk:zoomsdk:6.7.2')
```

Other observed setup details:

- Java/Kotlin target 17 in sample.
- Wrapper maps many `JoinMeetingOptions` / `StartMeetingOptions` flags.
- `language` setting is consumed by native bridge during `updateMeetingSetting`.

Always verify against your app's RN/Gradle/Kotlin compatibility matrix.
````

</details>
