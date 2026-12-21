# BYOS(独自のストレージ)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/video-sdk-bring-your-own-storage.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/video-sdk-bring-your-own-storage.md`

# BYOS(独自のストレージ)

クラウド録画を保存したビデオSDK機能 **直接** Amazon S3 の Bucket に。ダウンロードは不要です。

> **公式の文書:** https://developers.zoom.us/docs/build/storage/

## BYOSの仕組み

``````text
┌─────────────────┐                    ┌─────────────────┐
│ 動画SDK │ │ AWS │
│ セッション │ ダイレクトアップロード │ S3 Bucket │
│                 │ ──────────────────►│                 │
│ レコーディング... │ (IAMロール │ .mp4 .m4a .txt │
│ │ │
└─────────────────┘                    └─────────────────┘
``````

## BYOSと録画ダウンロードパイプライン

| ビジョン | BYOS(動画SDK) | 録画ダウンロードパイプライン |
|--------|------------------|----------------------------|
| 作品の使い方 | ZoomはS3に直接書き込む | ZoomからダウンロードしてS3にアップロード |
| 取扱製品 | ビデオSDKのみ | Zoom会議 |
| レイテンシー | 録画中 | 録音完了後 |
| インフラ | S3 バケット + 認証情報 | Webhookサーバー + コードをダウンロード |
| 帯域幅のコスト | なし(S3へ直行) | ダウンロード代金のお支払い |

## 前提条件

- 映像SDKアカウント **クラウド録画アドオンプラン** (ユニバーサルクレジットプランはこちら)
- 管理者アクセスによるAWSアカウント
- Amazon S3 バケット

## S3ファイルパス構造

BYOS の録画は、次の形式で保存されます。

``````text
バケット/{バックネーム}/cmr/byos/{YYY}/{MM}/{DD}/{GUID}/ cmr_byos /
``````

## 設定

### ステップ1:S3バケットを作成する

「全ての公共アクセスをブロック」でプライベートS3バケットを作成可能。

### ステップ2:ZoomポータルでBYOSを有効にする

1. 行き方 **開発者アカウントのWebポータル**
2. ナビゲート **アカウントの設定** → **総合案内** → **通信コンテンツストレージの場所**
3. トーグル **独自のストレージを持たせます**
4. クリック **ストレージの管理** → **ストレージを追加**

### ステップ3:認証方法の選択

#### オプション A: AWS アクセスキー (シンプル)

1. 入園 **アクセスキーID** と **アクセスシークレットキー**
2. Zoom はこれらの値を暗号化します
3. クリック **保存する**

#### オプションB:クロスアカウントアクセス(よりセキュア)

1. **ARN を入力** フォーマット:
``````text
   学習:aws:iam:: YOUR_AWS_ACCOUNT_ID :role/ZoomArchivingRole
``````

2. **ZoomアカウントIDを取得する** ARNフィールドの下のヘルプテキストから、または[口座設定 API の取得](https://developers.zoom.us/docs/api/accounts/#tag/accounts/get/accounts/{accountId}/settings)経由で

3. **IAMポリシーを作成する** これらの許可を得て:

``````text
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "S3BucketList",
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket",
        "s3:GetBucketLocation"
      ],
      "Resource": "arn:aws:s3:::your_bucket_name"
    },
    {
      "Sid": "S3ObjectAccess",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::your_bucket_name/*"
    }
  ]
}
``````

4. **信頼関係を創造する** IAMの役割について:

``````text
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "Zoom_ARN"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "YOUR_ZOOM_ACCOUNT_ID"
        }
      }
    }
  ]
}
``````

### ステップ4:構成を検証して下さい

Zoomは、HTTP PUT、GET、およびリスト操作を Bucket から実行して認証情報を検証します。

### ステップ5:テスト

S3 バケットにビデオ SDK セッションを録画し、録音が表示されることを確認します。

## ストレージの場所の管理

- **複数の場所:** 複数のストレージの場所を追加できますが、デフォルトは1つだけです。
- **デフォルトを転換して下さい:** デフォルト位置を変更するには、 ellipsis メニューを使用します。
- **削除:** 保存場所のみを削除できません。

### API による

利用する [ビデオSDK BYOSストレージAPI](https://developers.zoom.us/docs/api/video-sdk/#tag/byos-storage) :

| エンドポイント | 説明 |
|----------|-------------|
| `GET /v2/videosdk/byos/storage` | リストの保存場所 |
| `POST /v2/videosdk/byos/storage` | 保存場所の追加 |
| `DELETE /v2/videosdk/byos/storage/{storageId}` | 保存場所の削除 |
| `PATCH /v2/videosdk/byos/storage/{storageId}` | ストレージの場所の更新 |

## 記録の管理

[クラウド録画API](https://developers.zoom.us/docs/api/video-sdk/#tag/cloud-recording) を使用して、BYOS 録画の管理、再生、ダウンロードを行います。

**重要:** クラウド録画には2つのコンポーネントがあります。

| コンポーネント | 所在地:東京都 | 管理する |
|-----------|----------|------------|
| メタデータ | Zoom(ポータル) | Zoom API/Webポータル |
| ファイルの記録 | S3 バケット | AWS / AWS の |

## Webポータルの制限

Zoomウェブポータルは、S3ファイルではなく**メタデータ**のみを管理します。

- **ポータルで削除する** → メタデータのみを削除し、S3ファイルが残っている
- **ゴミの回復** → 再有効再生可能再生まで30日以内にメタデータを復元
- **30日以降** → メタデータが完全に削除され、ポータル再生なし(S3のファイルはまだ)

**推薦:** BYOS 録画を完全に制御するための API を使用します。

## BYOSを無効にする効果

| 対応 | メタデータ | S3ファイル |
|--------|----------|----------|
| BYOSオフを切り替える | 記録ページから削除 | 不満の |
| 保存場所の削除 | 記録ページから削除 | 不満の |

**警告:** 両方のアクションはメタデータを永久に削除します。同じストレージの場所を再追加しても、ポータルで再生を復元しません。

## 問題への対処

### ストレージの場所を検証する

1. クリック **ストレージの管理**
2. クリック **エリプシ** → **検証**

このテスト領域、バケット、および認証情報。

### AWS CloudTrail のチェック

`AssumeRole` または `PutObject` エラーを探します。

``````text
aws cloudtrail lookup-events \
  --lookup-attributes AttributeKey=EventName,AttributeValue=AssumeRole
``````

### よくある問題

| 問題 | 原因 | 修正方法 |
|-------|-------|-----|
| アップロード失敗 | 無効な資格情報 | アクセスキーまたはIAMの役割を検証する |
| 許可拒否 | S3 の許可を欠く | IAMポリシーにすべての必要なアクションがチェック |
| バケットが見つかりません | 間違った地域/名前 | バケット名と地域を正確に確認 |

## セキュリティベストプラクティス

1. **クロスアカウントアクセス** 可能であればアクセスキーを上回る
2. **外部IDの設定** ZoomアカウントID(混乱した副証を提示)
3. **S3 暗号化を有効にします** (SSE-S3 または SSE-KMS)
4. **Bucket のバージョンアップを有効にする** 回復のため
5. **監査IAMの役割** 少なくとも特権の規則的な
6. **ピーク時間外で削除** 不完全なアップロードを避けるため

## 参考資料

- **BYOSの概要:** https://developers.zoom.us/docs/build/storage/
- **開始する:** https://developers.zoom.us/docs/build/storage-get-started/
- **ストレージの管理:** https://developers.zoom.us/docs/build/storage-manage/
- **BYOSストレージAPI:** https://developers.zoom.us/docs/api/video-sdk/#tag/byos-storage
- **クラウド録画 API:** https://developers.zoom.us/docs/api/video-sdk/#tag/cloud-recording

---

<details>
<summary>原文を開く</summary>

````text
# BYOS (Bring Your Own Storage)

Video SDK feature that saves cloud recordings **directly** to your Amazon S3 bucket. No downloading required.

> **Official docs:** https://developers.zoom.us/docs/build/storage/

## How BYOS Works

```
┌─────────────────┐                    ┌─────────────────┐
│   Video SDK     │                    │    Your AWS     │
│    Session      │   Direct Upload    │    S3 Bucket    │
│                 │ ──────────────────►│                 │
│  Recording...   │   (via IAM role    │  .mp4 .m4a .txt │
│                 │    or access key)  │                 │
└─────────────────┘                    └─────────────────┘
```

## BYOS vs Recording Download Pipeline

| Aspect | BYOS (Video SDK) | Recording Download Pipeline |
|--------|------------------|----------------------------|
| How it works | Zoom writes directly to your S3 | You download from Zoom, upload to S3 |
| Products | Video SDK only | Zoom Meetings |
| Latency | During recording | After recording completes |
| Your infrastructure | Just S3 bucket + credentials | Webhook server + download code |
| Bandwidth cost | None (direct to S3) | You pay for download |

## Prerequisites

- Video SDK account with **Cloud Recording add-on plan** (Universal Credit plans include this)
- AWS account with administrator access
- Amazon S3 bucket

## S3 File Path Structure

BYOS recordings are stored at:

```
Buckets/{bucketName}/cmr/byos/{YYYY}/{MM}/{DD}/{GUID}/cmr_byos/
```

## Setup

### Step 1: Create S3 Bucket

Create a private S3 bucket with "Block all public access" enabled.

### Step 2: Enable BYOS in Zoom Portal

1. Go to **Developer account web portal**
2. Navigate to **Account Settings** → **General** → **Communications Content Storage Location**
3. Toggle **Bring Your Own Storage** on
4. Click **Manage Storage** → **Add Storage**

### Step 3: Choose Authentication Method

#### Option A: AWS Access Key (Simpler)

1. Enter your **Access Key ID** and **Access Secret Key**
2. Zoom encrypts these values
3. Click **Save**

#### Option B: Cross Account Access (More Secure)

1. **Enter Your ARN** in format:
   ```
   arn:aws:iam::YOUR_AWS_ACCOUNT_ID:role/ZoomArchivingRole
   ```

2. **Get Zoom Account ID** from the help text below the ARN field, or via [Get Account Settings API](https://developers.zoom.us/docs/api/accounts/#tag/accounts/get/accounts/{accountId}/settings)

3. **Create IAM Policy** with these permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "S3BucketList",
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket",
        "s3:GetBucketLocation"
      ],
      "Resource": "arn:aws:s3:::your_bucket_name"
    },
    {
      "Sid": "S3ObjectAccess",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::your_bucket_name/*"
    }
  ]
}
```

4. **Create Trust Relationship** for the IAM role:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "Zoom_ARN"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "YOUR_ZOOM_ACCOUNT_ID"
        }
      }
    }
  ]
}
```

### Step 4: Verify Configuration

Zoom performs HTTP PUT, GET, and LIST operations against your bucket to validate credentials.

### Step 5: Test

Record a Video SDK session and verify recordings appear in your S3 bucket.

## Managing Storage Locations

- **Multiple locations:** You can add multiple storage locations, but only one is the default
- **Switch default:** Use the ellipsis menu to change the default location
- **Delete:** Cannot delete the only storage location; add another first

### Via API

Use the [Video SDK BYOS Storage APIs](https://developers.zoom.us/docs/api/video-sdk/#tag/byos-storage):

| Endpoint | Description |
|----------|-------------|
| `GET /v2/videosdk/byos/storage` | List storage locations |
| `POST /v2/videosdk/byos/storage` | Add storage location |
| `DELETE /v2/videosdk/byos/storage/{storageId}` | Delete storage location |
| `PATCH /v2/videosdk/byos/storage/{storageId}` | Update storage location |

## Managing Recordings

Use the [Cloud Recording APIs](https://developers.zoom.us/docs/api/video-sdk/#tag/cloud-recording) to manage, play, and download BYOS recordings.

**Important:** Cloud recordings have two components:

| Component | Location | Managed by |
|-----------|----------|------------|
| Metadata | Zoom (portal) | Zoom APIs / Web Portal |
| Recording files | Your S3 bucket | You / AWS |

## Web Portal Limitations

The Zoom web portal only manages **metadata**, not S3 files:

- **Delete in portal** → Only removes metadata, S3 files remain
- **Trash recovery** → Restore metadata within 30 days to re-enable playback
- **After 30 days** → Metadata permanently deleted, no portal playback (files still in S3)

**Recommendation:** Use APIs for full control over BYOS recordings.

## Effects of Disabling BYOS

| Action | Metadata | S3 Files |
|--------|----------|----------|
| Toggle BYOS off | Deleted from Recordings page | Unaffected |
| Delete storage location | Deleted from Recordings page | Unaffected |

**Warning:** Both actions permanently remove metadata. Re-adding the same storage location won't restore playback in the portal.

## Troubleshooting

### Verify Storage Location

1. Click **Manage Storage**
2. Click **ellipsis** → **Verify**

This tests region, bucket, and credentials.

### Check AWS CloudTrail

Look for `AssumeRole` or `PutObject` errors:

```bash
aws cloudtrail lookup-events \
  --lookup-attributes AttributeKey=EventName,AttributeValue=AssumeRole
```

### Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| Upload fails | Invalid credentials | Verify access key or IAM role |
| Permission denied | Missing S3 permissions | Check IAM policy has all required actions |
| Bucket not found | Wrong region/name | Verify bucket name and region match exactly |

## Security Best Practices

1. **Use Cross Account Access** over access keys when possible
2. **Set External ID** to your Zoom account ID (prevents confused deputy)
3. **Enable S3 encryption** (SSE-S3 or SSE-KMS)
4. **Enable bucket versioning** for recovery
5. **Audit IAM roles** regularly for least privilege
6. **Delete during off-peak hours** to avoid incomplete uploads

## Resources

- **BYOS Overview:** https://developers.zoom.us/docs/build/storage/
- **Get Started:** https://developers.zoom.us/docs/build/storage-get-started/
- **Manage Storage:** https://developers.zoom.us/docs/build/storage-manage/
- **BYOS Storage APIs:** https://developers.zoom.us/docs/api/video-sdk/#tag/byos-storage
- **Cloud Recording APIs:** https://developers.zoom.us/docs/api/video-sdk/#tag/cloud-recording
````

</details>
