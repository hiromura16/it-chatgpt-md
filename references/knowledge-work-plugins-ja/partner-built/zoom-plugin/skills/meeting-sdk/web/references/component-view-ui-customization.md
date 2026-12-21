# Webコンポーネントビュー:UIのカスタマイズとリミネーション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/references/component-view-ui-customization.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/references/component-view-ui-customization.md`

## 定義情報

title: 「Web コンポーネント ビュー: UI のカスタマイズとリミネーション」


# Webコンポーネントビュー:UIのカスタマイズとリミネーション

次のような一般的な質問があります。

- 「ミーティング情報/パスコード/招待URLを非表示にするにはどうすればよいですか?」
- 「参加者の削除方法/音声/ビデオ/共有ボタン」
- 「ミーティングSDK UIを完全にカスタマイズできますか?

## 最初に: 確認して下さい 眺めのタイプ

- **コンポーネントビュー** (npm): `ZoomMtgEmbedded.createClient()`
- **クライアントビュー** (CDN): `ZoomMtg.*`

カスタマイズ可能なノブは異なります。

## コンポーネントビューのカスタマイズエントリポイント

コンポーネント ビューのカスタマイズは`client.init({ customize: { ... } })`を介して行われます。

最も一般的なノブは `customize.meetingInfo` で、これは「情報を保存する」表面に表示されているものを制御します。

参照例:
- `meeting-sdk/web/component-view/SKILL.md` (オブジェクトセクションをカスタマイズ)
- `meeting-sdk/web/SKILL.md` (キーオプションスニペット)

## 「食の情報」を隠す(笑) Topic/MN/Passcode/Invite )

フィールドの表示をコントロールするためには、 `customize.meetingInfo` を使用します。

重要:このコントロールは**SDK UI ディスプレイ**を制御します。会議のセキュリティ設定を変更しません。

## デフォルトボタンの削除 ( Participants/Audio/Video/Share )

フォーラムの期待ミスマッチ:SDKは**アクセサリー**カスタムツールバーボタンをサポートしていますが、「すべての組み込み制御を除去する」ことは必ずしもサポートされていません(そして、Zoom UIをシャックアウトすることは脆弱であり、SDKの更新を突破することができます)。

推奨回答パターン:

1. 削除したいと理由(UX対コンプライアンス)を正確に制御するかどうかを尋ねます。
2. コンプライアンス/ポリシー要件(例:「プレベント録画/スクリーンキャプチャ」)の場合、その場合は**SDK UI 経由での完全で解決できない**として処理します。
3. UX の場合:
   - 優遇措置 `customize` オプション
   - それ以外の場合は、何が何であるかについての期待を設定し、制御可能ではありません

## CSS ハックを第一次戦略として使用しないでください

*can* は CSS セレクターで要素を隠すこともありますが、:
- 壊れやすい
- アクセシビリティ/フローを遮断できる
- 意図した製品行動に反する可能性があります

まずは公式のノブを使用してください。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Web Component View: UI Customization and Limitations"
---

# Web Component View: UI Customization and Limitations

This addresses common questions like:

- “How do I hide meeting info / passcode / invite URL?”
- “How do I remove Participants / Audio / Video / Share buttons?”
- “Can I fully customize the Meeting SDK UI?”

## First: Confirm View Type

- **Component View** (npm): `ZoomMtgEmbedded.createClient()`
- **Client View** (CDN): `ZoomMtg.*`

The available customization knobs differ.

## Component View Customization Entry Point

Component View customization is done via `client.init({ customize: { ... } })`.

The most common knob is `customize.meetingInfo`, which controls what shows in “meeting info” surfaces.

Example reference:
- `meeting-sdk/web/component-view/SKILL.md` (Customize Object section)
- `meeting-sdk/web/SKILL.md` (Key options snippet)

## Hiding “Meeting Info” (Topic/MN/Passcode/Invite)

Use `customize.meetingInfo` to control which fields are displayed.

Important: this controls what the **SDK UI displays**. It does not change the meeting’s underlying security settings.

## Removing Default Buttons (Participants/Audio/Video/Share)

Forum expectation mismatch: the SDK supports **adding** custom toolbar buttons, but “removing all built-in controls” is not always supported (and CSS-hacking the Zoom UI is brittle and can break across SDK updates).

Recommended answer pattern:

1. Ask which exact controls they want removed and why (UX vs compliance).
2. If it’s a compliance/policy requirement (e.g. “prevent recording/screen capture”), treat it as **not solvable purely via SDK UI**.
3. If it’s UX:
   - prefer supported `customize` options
   - otherwise, set expectations about what is and isn’t controllable

## Don’t Use CSS Hacks as a Primary Strategy

You *can* sometimes hide elements with CSS selectors, but:
- it is fragile
- it can break accessibility/flow
- it may violate intended product behavior

Use official knobs first.

````

</details>
