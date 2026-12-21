# 環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/references/environment-variables.md`

# 環境変数

## JWT Auth の必須

| 変数 | 必須 | 説明 |
|----------|----------|-------------|
| `ZOOM_API_KEY` | はい | JWT `iss` クレームで用いられるビルドプラットフォーム発行主 |
| `ZOOM_API_SECRET` | はい | ビルドプラットフォームのサインシークレット( `HS256` JWT生成用) |

有効な設定値として `${ZOOM_API_KEY}` などのシェルプレースホルダーを扱いません。

## 一般的なアプリ変数

| 変数 | 必須 | 説明 |
|----------|----------|-------------|
| `PORT` | いいえ | ローカルサーバーポート |
| `LANGUAGE` | いいえ | デフォルト言語コード( `en-US`) |

## バッチ/S3変数

| 変数 | バッチに必要な | 説明 |
|----------|--------------------|-------------|
| `S3_INPUT_URI` | 普通 | 接頭辞またはファイル URI |
| `S3_OUTPUT_URI` | 普通 | 出力トランスクリプトの宛先 |
| `AWS_ACCESS_KEY_ID` | 事前署名されたアクセスを使用しない場合 | AWS認証 |
| `AWS_SECRET_ACCESS_KEY` | 事前署名されたアクセスを使用しない場合 | AWS認証 |
| `AWS_SESSION_TOKEN` | 恋物癖 | 一時的なクレデンシャルトークン |

## Webhook 変数

| 変数 | 必須 | 説明 |
|----------|----------|-------------|
| `WEBHOOK_URL` | 任意 | バッチ通知のためのパブリックHTTPSコールバック |
| `WEBHOOK_SECRET` | オプションが推奨 | HMAC シークレットは、Zoomコールバック署名を検証するために使用しました |

## それらの価値を見つける場所

- ビルドプラットフォームの認証:Zoom開発者ポータル/アプリ認証ページを作成。
- S3 URI:クラウドストレージパスの設計。
- AWSの資格情報: IAMまたはSTS発行の一時的な資格情報。
- Webhook URL: 管理する HTTPS のパブリックエンドポイント。

---

<details>
<summary>原文を開く</summary>

````text
# Environment Variables

## Required for JWT Auth

| Variable | Required | Description |
|----------|----------|-------------|
| `ZOOM_API_KEY` | Yes | Build-platform issuer key used in the JWT `iss` claim |
| `ZOOM_API_SECRET` | Yes | Build-platform signing secret for `HS256` JWT generation |

Do not treat shell placeholders such as `${ZOOM_API_KEY}` as valid configured values.

## Common App Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `PORT` | No | Local server port |
| `LANGUAGE` | No | Default language code such as `en-US` |

## Batch / S3 Variables

| Variable | Required for batch | Description |
|----------|--------------------|-------------|
| `S3_INPUT_URI` | Usually | Input prefix or file URI |
| `S3_OUTPUT_URI` | Usually | Output transcript destination |
| `AWS_ACCESS_KEY_ID` | If not using pre-signed access | AWS credential |
| `AWS_SECRET_ACCESS_KEY` | If not using pre-signed access | AWS credential |
| `AWS_SESSION_TOKEN` | Often | Temporary credential token |

## Webhook Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `WEBHOOK_URL` | Optional | Public HTTPS callback for batch notifications |
| `WEBHOOK_SECRET` | Optional but recommended | HMAC secret used to verify Zoom callback signatures |

## Where to Find These Values

- Build-platform credentials: Zoom developer portal / Build app credential page.
- S3 URIs: your cloud storage path design.
- AWS credentials: IAM or STS-issued temporary credentials.
- Webhook URL: public HTTPS endpoint you control.
````

</details>
