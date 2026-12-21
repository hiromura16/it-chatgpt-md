# カスタマーサポート共同閲覧

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/customer-support-cobrowsing.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/customer-support-cobrowsing.md`

# カスタマーサポート共同閲覧

支援エージェントと顧客間のリアルタイムの共同閲覧を可能にし、問題解決とフォーム補完の支援を行います。

## ユースケースの概要

**問題**: お客様が課題を記述したり、複雑なフォームを完成させたり、長いサポートコールと高い不満につながるのは難しい。

**解決方法** : ZoomレンズのコブラウスSDKを実装し、サポートエージェントがリアルタイムでお客様のブラウザを表示および支援できるようにします。また、機密データに対するプライバシー制御も搭載しています。

**関連スキル**: 
- [Zoomレンズの連結SDK](../../cobrowse-sdk/SKILL.ja.md)
- [コンタクトセンターの統合](contact-center-integration.md)

## 建築設計

``````text
┌──────────────────────┐         ┌──────────────────────┐
│ カスタマーサポート │ │ サポートエージェント │
│ │ │
│ • PIN の共有 │ シンク │ • 案内を提供 │
│ • 支援を受ける │ │ • 注釈を描画する │
└──────────────────────┘         └──────────────────────┘
           │                                │
           └────────────┬───────────────────┘
                        ▼
              ┌──────────────────────┐
              │ Auth サーバー │
              │ • JWT を生成 │
              │ • ログセッション │
              │ • 代理店を追跡する │
              └──────────────────────┘
``````

## 実装工程

### 1. 認証サーバーの設定

``````text
// server.js - JWTトークン生成
const express = require('express');
const { KJUR } = require('jsrsasign');

app.post('/cobrowse-token', (req, res) => {
  const { role, userId, userName, caseId } = req.body;
  
  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + 60 * 60 * 2; // 2時間
  
  const payload = {
    app_key: process.env.ZOOM_SDK_KEY,
    role_type: role,  // 1 = 顧客、2 = 代理店
    user_id: userId,
    user_name: userName,
    iat,
    exp
  };
  
  const token = KJUR.jws.JWS.sign('HS256', 
    JSON.stringify({ alg: 'HS256', typ: 'JWT' }), 
    JSON.stringify(payload), 
    process.env.ZOOM_SDK_SECRET
  );
  
  // 追跡のためのログセッション
  logCobrowseSession(caseId, userId, role);
  
  res.json({ token });
});
``````

### 2. カスタマーサポートページを統合

``````text
<!-- support.html -->
<!DOCTYPE html>
<html>
<head>
  <script type="module">
    const ZOOM_SDK_KEY = 'YOUR_SDK_KEY';
    
    // ロード・コブラウスSDK
    (function(r, a, b, f, c, d) {
      r[f] = r[f] || { init: function() { r.ZoomCobrowseSDKInitArgs = arguments }};
      var fragment = a.createDocumentFragment();
      function loadJs(url) {
        c = a.createElement(b);
        d = a.getElementsByTagName(b)[0];
        c["async"] = false;
        c.src = url;
        fragment.appendChild(c);
      }
      loadJs(`https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js/2.13.2`);
      d.parentNode.insertBefore(fragment, d);
    })(window, document, "script", "ZoomCobrowseSDK");
  </script>
</head>
<body>
  <div id="support-widget">
    <button id="start-cobrowse">Get Support Help</button>
    <div id="pin-display" style="display:none;">
      <p>Share this PIN with your support agent:</p>
      <div id="pin-code"></div>
    </div>
  </div>
  
  <!-- Customer form with sensitive fields -->
  <form id="customer-form">
    <input name="name" placeholder="Full Name">
    <input name="email" placeholder="Email">
    <input name="ssn" class="pii-mask" placeholder="SSN">
    <input name="account" class="pii-mask" placeholder="Account Number">
  </form>
  
  <script>
    let sessionRef = null;
    
    const settings = {
      allowAgentAnnotation: true,    // エージェントはフィールドを強調表示できます
      allowCustomerAnnotation: false, // 顧客をアノテートできません
      piiMask: {
        maskType: "custom_input",
        maskCssSelectors: ".pii-mask"  // エージェントから機密フィールドを隠す
      }
    };
    
    ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
      if (success) {
        sessionRef = session;
        
        session.on("pincode_updated", (payload) => {
          document.getElementById("pin-code").innerText = payload.pincode;
          document.getElementById("pin-display").style.display = "block";
        });
        
        session.on("agent_joined", () => {
          console.log("Support agent connected");
          showNotification("Agent is now viewing your screen");
        });
      }
    });
    
    document.getElementById("start-cobrowse").addEventListener("click", async () => {
      const caseId = getCurrentCaseId();
      
      const response = await fetch("/cobrowse-token", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 1,
          userId: "customer_" + Date.now(),
          userName: "Customer",
          caseId: caseId
        })
      });
      
      const { token } = await response.json();
      sessionRef.start({ sdkToken: token });
    });
  </script>
</body>
</html>
``````

### 3. エージェントポータルの統合

``````text
<!-- agent-portal.html -->
<!DOCTYPE html>
<html>
<head>
  <title>Support Agent - Co-Browse</title>
</head>
<body>
  <div class="agent-dashboard">
    <div class="case-info">
      <h2>Case #<span id="case-id"></span></h2>
      <p>Customer: <span id="customer-name"></span></p>
    </div>
    
    <iframe 
      id="cobrowse-frame"
      width="1024" 
      height="768"
      allow="autoplay *; camera *; microphone *; display-capture *; geolocation *;"
    ></iframe>
  </div>
  
  <script>
    async function loadCobrowseSession(caseId) {
      const response = await fetch("/cobrowse-token", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 2,
          userId: "agent_" + Date.now(),
          userName: getAgentName(),
          caseId: caseId
        })
      });
      
      const { token } = await response.json();
      
      const iframe = document.getElementById("cobrowse-frame");
      iframe.src = `https://us01-zcb.zoom.us/sdkapi/zcb/frame-templates/desk?access_token=${token}`;
    }
    
    // ケースが要求するときにコブラウスをロードする
    const caseId = getCurrentCaseId();
    loadCobrowseSession(caseId);
  </script>
</body>
</html>
``````

## 主な機能

### プライバシーのマスキング

機密顧客データを自動で隠す:

``````text
const settings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: ".pii-mask, .sensitive, [data-private]",
    maskHTMLAttributes: "data-private=true"
  }
};
``````

**マスクされるものは:**
- 社会保障番号
- クレジットカード番号
- 銀行口座番号
- パスワード
- 任意のフィールドと `.pii-mask` クラス

### 注釈ツール

エージェントは、顧客を視覚的に導くことができます。
- **ペンツール** : ハイライトフォームフィールド
- **レクタン** : サークル重要なセクション
- **ポインター** : 特定の要素への直接的な注意

### セッション管理

すべての共同セッションを追跡し、ログに記録します。

``````text
function logCobrowseSession(caseId, userId, role) {
  const log = {
    caseId,
    userId,
    role: role === 1 ? 'customer' : 'agent',
    timestamp: new Date(),
    sessionType: 'cobrowse'
  };
  
  database.sessions.insert(log);
}
``````

## ケースシナリオの使用

### シナリオ1:複雑なフォームアシスタンス

**背景** : 多段の保険申請でお客様との闘い

**フローリング**:
1. フォームページで「ヘルプ」をクリック
2. PIN生成と表示
3. 顧客コールサポート、PIN の共有
4. エージェントはPINを入力し、顧客のフォームを参照してください
5. エージェントは、次のフィールドを強調するためにアノテーションを使用します
6. リアルタイムの指導でフォームを記入
7. エージェントからマスクされた感度フィールド(SSN、医療情報)

**アウトカム** : フォームは5分と20分電話で完了

### シナリオ2:技術的なトラブルシューティング

**背景** : お客さまがアカウント設定が見つからない場合

**フローリング**:
1. 顧客によるヘルプチャットからのフォロー
2. エージェントがセッションに参加
3. エージェントは、ナビゲーションパスを表示するポインタを使用します
4. 顧客は視覚指導に従います
5. リアルタイムで解決する問題

**アウトカム** : 画面共有ソフトウェア不要、即時の解像度

### シナリオ3:新規ユーザーをオンボーディング

**背景** : 初めての利用者はガイド付きツアーが必要です

**フローリング**:
1. オンボーディングスペシャリストが共同進行を開始
2. PINで顧客参加
3. 機能によるスペシャリストガイド
4. 注釈はキー機能のハイライト
5. お客様がブラウザでフォローする

**アウトカム** : インタラクティブなオンボーディング、より高い完了率

## セキュリティの考慮事項

### 1. 個人情報保護の遵守

``````text
// GDPR/CCPA準拠のデータ処理
const privacySettings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: ".pii-mask"
  },
  sessionRecording: false,  // セッションを記録しない
  dataRetention: "24h"      // 自動削除セッションログ
};
``````

### 2. エージェント認証

``````text
// トークン生成前のエージェントの資格情報を確認する
async function validateAgent(agentId) {
  const agent = await database.agents.findOne({ id: agentId });
  
  if (!agent || !agent.cobrowseEnabled) {
    throw new Error("Agent not authorized for cobrowse");
  }
  
  return agent;
}
``````

### 3. セッション制限

- 顧客セッションごとの最大5の代理店
- 2時間トークン有効期限
- アクティビティーで自動セッション終了(10分)
- すべての接続に必要な HTTPS

## メトリックと分析

参照の有効性を追跡して下さい:

``````text
// セッションメトリックの追跡
const metrics = {
  sessionDuration: calculateDuration(startTime, endTime),
  issueResolved: true,
  customerSatisfaction: 5,
  formFieldsCompleted: 12,
  annotationsUsed: 8
};

analytics.track('cobrowse_session_completed', metrics);
``````

**主メトリック**:
- 平均セッションの持続期間
- 問題解決率
- 顧客満足度(CSAT)
- タイム保存と電話サポート
- 変換率(フォーム完了)

## 既存システムとの統合

### Salesforceの統合

``````text
// Salesforce ケースにコールブラウスセッションをログ化
async function logToSalesforce(caseId, sessionData) {
  await salesforce.cases.update(caseId, {
    Cobrowse_Session_Date__c: new Date(),
    Cobrowse_PIN__c: sessionData.pin,
    Agent_Id__c: sessionData.agentId,
    Session_Duration__c: sessionData.duration
  });
}
``````

### Zendesk の統合

``````text
// Zendeskチケットにcobrowse Noteを追加
await zendesk.tickets.addComment(ticketId, {
  body: `Cobrowse session completed. PIN: ${pin}. Duration: ${duration}`,
  public: false
});
``````

## 推奨事項

1. **明確なプライバシーの開示**
   - エージェントが見えるものを顧客に知らせる
   - 「画面を表示しているエージェント」バナーを表示

2. **選択的なマスキング**
   - 必要に応じてデフォルトでマスク、非マスク
   - 利用する `.pii-mask` クラスのゴミ

3. **セッションログ**
   - コンプライアンスのためのすべてのセッションを追跡
   - 品質保証のためのログエージェントの行動

4. **エージェントトレーニング**
   - プライバシー管理に関するエージェントの訓練
   - 注釈のベストプラクティスを確立する

5. **顧客同意**
   - 開始する前に明示的な同意を得る
   - いつでもエンドセッションをすることができます

## コストの考慮事項

**ZoomSDKの価格設定**:
- 借入金/出金
- SDK ユニバーサルクレジットが必要
- 見る [Zoom価格](https://zoom.us/pricing/sdk)

**見積り費用**:
- 100回/日×10分=1,000分/日
- ～プランにより30～50日

## 関連するリソース

- [Zoomレンズの共同ブラウズSDKの文書](../../cobrowse-sdk/SKILL.ja.md)
- [ガイドを始める](../../cobrowse-sdk/get-started.md)
- [セッションイベント 参照](../../cobrowse-sdk/references/session-events.md)
- [プライバシーのマスキング例](../../cobrowse-sdk/examples/privacy-masking.md)
- [コンタクトセンターの統合](contact-center-integration.md)

## よくある問題

**問題** : PINが見られない 
**解決方法** : チェック `pincode_updated` ハンドラが適切に添付されている

**問題** : エージェントは機密データを参照 
**解決方法** : 機密フィールドに適用される `.pii-mask` クラスを検証する

**問題** : セッションがページのリフレッシュに切断される 
**解決方法** : 自動接続パターンの実装([自動再接続](../../cobrowse-sdk/examples/auto-reconnection.md)参照)

## 次の手順

1. レビュー [ガイドを始める](../../cobrowse-sdk/get-started.md)
2. authサーバーの設定 [JWT認証](../../cobrowse-sdk/concepts/jwt-authentication.md)
3. 顧客ページを連携 [顧客統合](../../cobrowse-sdk/examples/customer-integration.md)
4. エージェントポータルをデプロイする [エージェントの統合](../../cobrowse-sdk/examples/agent-integration.md)
5. プライバシーのマスクを検査 [プライバシーのマスキング例](../../cobrowse-sdk/examples/privacy-masking.md)

---

<details>
<summary>原文を開く</summary>

````text
# Customer Support Co-Browsing

Enable real-time collaborative browsing between support agents and customers for efficient issue resolution and form completion assistance.

## Use Case Overview

**Problem**: Customers struggle to describe issues or complete complex forms, leading to long support calls and high frustration.

**Solution**: Implement Zoom Cobrowse SDK to allow support agents to view and assist customers' browsers in real-time, with privacy controls for sensitive data.

**Related Skills**: 
- [Zoom Cobrowse SDK](../../cobrowse-sdk/SKILL.md)
- [Contact Center Integration](contact-center-integration.md)

## Architecture

```
┌──────────────────────┐         ┌──────────────────────┐
│  Customer Browser    │         │  Support Agent       │
│  • View form/page    │◄───────►│  • View customer     │
│  • Share PIN         │  Sync   │  • Provide guidance  │
│  • Get assistance    │         │  • Draw annotations  │
└──────────────────────┘         └──────────────────────┘
           │                                │
           └────────────┬───────────────────┘
                        ▼
              ┌──────────────────────┐
              │  Your Auth Server    │
              │  • Generate JWTs     │
              │  • Log sessions      │
              │  • Track agents      │
              └──────────────────────┘
```

## Implementation Steps

### 1. Set Up Authentication Server

```javascript
// server.js - JWT token generation
const express = require('express');
const { KJUR } = require('jsrsasign');

app.post('/cobrowse-token', (req, res) => {
  const { role, userId, userName, caseId } = req.body;
  
  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + 60 * 60 * 2; // 2 hours
  
  const payload = {
    app_key: process.env.ZOOM_SDK_KEY,
    role_type: role,  // 1 = customer, 2 = agent
    user_id: userId,
    user_name: userName,
    iat,
    exp
  };
  
  const token = KJUR.jws.JWS.sign('HS256', 
    JSON.stringify({ alg: 'HS256', typ: 'JWT' }), 
    JSON.stringify(payload), 
    process.env.ZOOM_SDK_SECRET
  );
  
  // Log session for tracking
  logCobrowseSession(caseId, userId, role);
  
  res.json({ token });
});
```

### 2. Integrate Customer Support Page

```html
<!-- support.html -->
<!DOCTYPE html>
<html>
<head>
  <script type="module">
    const ZOOM_SDK_KEY = 'YOUR_SDK_KEY';
    
    // Load Cobrowse SDK
    (function(r, a, b, f, c, d) {
      r[f] = r[f] || { init: function() { r.ZoomCobrowseSDKInitArgs = arguments }};
      var fragment = a.createDocumentFragment();
      function loadJs(url) {
        c = a.createElement(b);
        d = a.getElementsByTagName(b)[0];
        c["async"] = false;
        c.src = url;
        fragment.appendChild(c);
      }
      loadJs(`https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js/2.13.2`);
      d.parentNode.insertBefore(fragment, d);
    })(window, document, "script", "ZoomCobrowseSDK");
  </script>
</head>
<body>
  <div id="support-widget">
    <button id="start-cobrowse">Get Support Help</button>
    <div id="pin-display" style="display:none;">
      <p>Share this PIN with your support agent:</p>
      <div id="pin-code"></div>
    </div>
  </div>
  
  <!-- Customer form with sensitive fields -->
  <form id="customer-form">
    <input name="name" placeholder="Full Name">
    <input name="email" placeholder="Email">
    <input name="ssn" class="pii-mask" placeholder="SSN">
    <input name="account" class="pii-mask" placeholder="Account Number">
  </form>
  
  <script>
    let sessionRef = null;
    
    const settings = {
      allowAgentAnnotation: true,    // Agent can highlight fields
      allowCustomerAnnotation: false, // Customer can't annotate
      piiMask: {
        maskType: "custom_input",
        maskCssSelectors: ".pii-mask"  // Hide sensitive fields from agent
      }
    };
    
    ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
      if (success) {
        sessionRef = session;
        
        session.on("pincode_updated", (payload) => {
          document.getElementById("pin-code").innerText = payload.pincode;
          document.getElementById("pin-display").style.display = "block";
        });
        
        session.on("agent_joined", () => {
          console.log("Support agent connected");
          showNotification("Agent is now viewing your screen");
        });
      }
    });
    
    document.getElementById("start-cobrowse").addEventListener("click", async () => {
      const caseId = getCurrentCaseId();
      
      const response = await fetch("/cobrowse-token", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 1,
          userId: "customer_" + Date.now(),
          userName: "Customer",
          caseId: caseId
        })
      });
      
      const { token } = await response.json();
      sessionRef.start({ sdkToken: token });
    });
  </script>
</body>
</html>
```

### 3. Agent Portal Integration

```html
<!-- agent-portal.html -->
<!DOCTYPE html>
<html>
<head>
  <title>Support Agent - Co-Browse</title>
</head>
<body>
  <div class="agent-dashboard">
    <div class="case-info">
      <h2>Case #<span id="case-id"></span></h2>
      <p>Customer: <span id="customer-name"></span></p>
    </div>
    
    <iframe 
      id="cobrowse-frame"
      width="1024" 
      height="768"
      allow="autoplay *; camera *; microphone *; display-capture *; geolocation *;"
    ></iframe>
  </div>
  
  <script>
    async function loadCobrowseSession(caseId) {
      const response = await fetch("/cobrowse-token", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 2,
          userId: "agent_" + Date.now(),
          userName: getAgentName(),
          caseId: caseId
        })
      });
      
      const { token } = await response.json();
      
      const iframe = document.getElementById("cobrowse-frame");
      iframe.src = `https://us01-zcb.zoom.us/sdkapi/zcb/frame-templates/desk?access_token=${token}`;
    }
    
    // Load cobrowse when case requires it
    const caseId = getCurrentCaseId();
    loadCobrowseSession(caseId);
  </script>
</body>
</html>
```

## Key Features

### Privacy Masking

Automatically hide sensitive customer data:

```javascript
const settings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: ".pii-mask, .sensitive, [data-private]",
    maskHTMLAttributes: "data-private=true"
  }
};
```

**What gets masked:**
- Social Security Numbers
- Credit Card Numbers
- Bank Account Numbers
- Passwords
- Any field with `.pii-mask` class

### Annotation Tools

Agents can guide customers visually:
- **Pen tool**: Highlight form fields
- **Rectangle**: Circle important sections
- **Pointer**: Direct attention to specific elements

### Session Management

Track and log all cobrowse sessions:

```javascript
function logCobrowseSession(caseId, userId, role) {
  const log = {
    caseId,
    userId,
    role: role === 1 ? 'customer' : 'agent',
    timestamp: new Date(),
    sessionType: 'cobrowse'
  };
  
  database.sessions.insert(log);
}
```

## Use Case Scenarios

### Scenario 1: Complex Form Assistance

**Context**: Customer struggles with multi-step insurance application

**Flow**:
1. Customer clicks "Get Help" on form page
2. PIN generated and displayed
3. Customer calls support, shares PIN
4. Agent enters PIN, sees customer's form
5. Agent uses annotation to highlight next field
6. Customer fills form with real-time guidance
7. Sensitive fields (SSN, medical info) masked from agent

**Outcome**: Form completed in 5 minutes vs 20 minutes phone call

### Scenario 2: Technical Troubleshooting

**Context**: Customer can't find account settings

**Flow**:
1. Customer initiates cobrowse from help chat
2. Agent joins session
3. Agent uses pointer to show navigation path
4. Customer follows visual guidance
5. Issue resolved in real-time

**Outcome**: No screen sharing software needed, instant resolution

### Scenario 3: Onboarding New Users

**Context**: First-time user needs guided tour

**Flow**:
1. Onboarding specialist starts cobrowse
2. Customer joins via PIN
3. Specialist guides through features
4. Annotations highlight key functions
5. Customer follows along in their browser

**Outcome**: Interactive onboarding, higher completion rate

## Security Considerations

### 1. Privacy Compliance

```javascript
// GDPR/CCPA compliant data handling
const privacySettings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: ".pii-mask"
  },
  sessionRecording: false,  // Don't record sessions
  dataRetention: "24h"      // Auto-delete session logs
};
```

### 2. Agent Authentication

```javascript
// Verify agent credentials before token generation
async function validateAgent(agentId) {
  const agent = await database.agents.findOne({ id: agentId });
  
  if (!agent || !agent.cobrowseEnabled) {
    throw new Error("Agent not authorized for cobrowse");
  }
  
  return agent;
}
```

### 3. Session Limits

- Max 5 agents per customer session
- 2-hour token expiration
- Automatic session end on inactivity (10 minutes)
- HTTPS required for all connections

## Metrics and Analytics

Track cobrowse effectiveness:

```javascript
// Track session metrics
const metrics = {
  sessionDuration: calculateDuration(startTime, endTime),
  issueResolved: true,
  customerSatisfaction: 5,
  formFieldsCompleted: 12,
  annotationsUsed: 8
};

analytics.track('cobrowse_session_completed', metrics);
```

**Key Metrics**:
- Average session duration
- Issue resolution rate
- Customer satisfaction (CSAT)
- Time saved vs phone support
- Conversion rate (form completion)

## Integration with Existing Systems

### Salesforce Integration

```javascript
// Log cobrowse session to Salesforce case
async function logToSalesforce(caseId, sessionData) {
  await salesforce.cases.update(caseId, {
    Cobrowse_Session_Date__c: new Date(),
    Cobrowse_PIN__c: sessionData.pin,
    Agent_Id__c: sessionData.agentId,
    Session_Duration__c: sessionData.duration
  });
}
```

### Zendesk Integration

```javascript
// Add cobrowse note to Zendesk ticket
await zendesk.tickets.addComment(ticketId, {
  body: `Cobrowse session completed. PIN: ${pin}. Duration: ${duration}`,
  public: false
});
```

## Best Practices

1. **Clear Privacy Disclosure**
   - Inform customer what agent can see
   - Display "Agent is viewing your screen" banner

2. **Selective Masking**
   - Mask by default, unmask if needed
   - Use `.pii-mask` class liberally

3. **Session Logging**
   - Track all sessions for compliance
   - Log agent actions for quality assurance

4. **Agent Training**
   - Train agents on privacy controls
   - Establish annotation best practices

5. **Customer Consent**
   - Get explicit consent before starting
   - Allow customer to end session anytime

## Cost Considerations

**Zoom SDK Pricing**:
- Pay per cobrowse minute
- SDK Universal Credits required
- See [Zoom pricing](https://zoom.us/pricing/sdk)

**Estimated Costs**:
- 100 sessions/day × 10 min avg = 1,000 minutes/day
- ~$30-50/day depending on plan

## Related Resources

- [Zoom Cobrowse SDK Documentation](../../cobrowse-sdk/SKILL.md)
- [Get Started Guide](../../cobrowse-sdk/get-started.md)
- [Session Events Reference](../../cobrowse-sdk/references/session-events.md)
- [Privacy Masking Example](../../cobrowse-sdk/examples/privacy-masking.md)
- [Contact Center Integration](contact-center-integration.md)

## Common Issues

**Issue**: Customer can't see PIN  
**Solution**: Check `pincode_updated` event handler is properly attached

**Issue**: Agent sees sensitive data  
**Solution**: Verify `.pii-mask` class applied to sensitive fields

**Issue**: Session disconnects on page refresh  
**Solution**: Implement auto-reconnection pattern (see [Auto-Reconnection](../../cobrowse-sdk/examples/auto-reconnection.md))

## Next Steps

1. Review [Get Started Guide](../../cobrowse-sdk/get-started.md)
2. Set up auth server using [JWT Authentication](../../cobrowse-sdk/concepts/jwt-authentication.md)
3. Integrate customer page with [Customer Integration](../../cobrowse-sdk/examples/customer-integration.md)
4. Deploy agent portal with [Agent Integration](../../cobrowse-sdk/examples/agent-integration.md)
5. Test privacy masking with [Privacy Masking Example](../../cobrowse-sdk/examples/privacy-masking.md)
````

</details>
